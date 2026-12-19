import json
import boto3
import os
from datetime import datetime, timezone, timedelta

REGION = os.getenv("AWS_REGION", "us-east-1")
INSTANCE_ID = os.environ["INSTANCE_ID"]
IOT_ENDPOINT = os.environ["IOT_ENDPOINT"]
TOPIC = os.getenv("IOT_TOPIC", "patch/compliance/status")

MAX_SCAN_AGE = timedelta(hours=24)

ssm = boto3.client("ssm", region_name=REGION)
iot = boto3.client(
    "iot-data",
    region_name=REGION,
    endpoint_url=IOT_ENDPOINT
)


def lambda_handler(event, context):
    now = datetime.now(timezone.utc)

    result = {
        "device_type": "patch_board",
        "status": "UNKNOWN",
        "severity": "UNKNOWN",
        "instance_id": INSTANCE_ID,
        "installed_patches": None,
        "missing_patches": None,
        "critical_patches": None,
        "failed_patches": None,
        "pending_reboot": None,
        "last_scan": None,
        "message": "Patch scan data is unavailable."
    }

    try:
        response = ssm.describe_instance_patch_states(
            InstanceIds=[INSTANCE_ID]
        )
        states = response.get("InstancePatchStates", [])

        if not states:
            result["message"] = "No patch scan data found."
        else:
            state = states[0]
            operation = state.get("Operation")
            scan_end = state.get("OperationEndTime")

            if scan_end:
                result["last_scan"] = (
                    scan_end.astimezone(timezone.utc).isoformat()
                )

            if operation != "Scan" or not scan_end:
                result["message"] = (
                    "A completed patch scan could not be verified."
                )
            elif now - scan_end.astimezone(timezone.utc) > MAX_SCAN_AGE:
                result["message"] = (
                    "Patch scan is older than 24 hours. Run a new scan."
                )
            else:
                missing = state.get("MissingCount", 0)
                critical = state.get("CriticalNonCompliantCount", 0)
                failed = state.get("FailedCount", 0)
                pending = state.get("InstalledPendingRebootCount", 0)

                result.update({
                    "installed_patches": state.get("InstalledCount", 0),
                    "missing_patches": missing,
                    "critical_patches": critical,
                    "failed_patches": failed,
                    "pending_reboot": pending > 0
                })

                if critical > 0 or failed > 0:
                    result.update({
                        "status": "RED",
                        "severity": "CRITICAL",
                        "message": "Critical non-compliance or patch failures detected."
                    })
                elif missing > 0 or pending > 0:
                    result.update({
                        "status": "YELLOW",
                        "severity": "MEDIUM",
                        "message": "Patch attention required."
                    })
                else:
                    result.update({
                        "status": "GREEN",
                        "severity": "LOW",
                        "message": "Server is compliant based on the latest scan."
                    })

    except Exception as error:
        print(f"Patch compliance check failed: {error}")
        result["message"] = (
            "Unable to verify patch compliance. Check Lambda logs."
        )

    print(json.dumps(result, indent=2))

    iot.publish(
        topic=TOPIC,
        qos=0,
        retain=True,
        payload=json.dumps(result).encode("utf-8")
    )

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }