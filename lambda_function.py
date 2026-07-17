import boto3

# AWS Clients
ec2 = boto3.client("ec2", region_name="ap-south-1")
sns = boto3.client("sns", region_name="ap-south-1")

# Replace with your SNS Topic ARN
TOPIC_ARN = "YOUR_SNS_TOPIC_ARN"


def lambda_handler(event, context):

    print("========== AWS COST OPTIMIZER STARTED ==========")

    response = ec2.describe_instances()

    stopped_instances = []

    for reservation in response["Reservations"]:

        for instance in reservation["Instances"]:

            instance_id = instance["InstanceId"]
            state = instance["State"]["Name"]

            print("\n--------------------------------")
            print(f"Instance ID : {instance_id}")
            print(f"State       : '{state}'")

            auto_stop = False

            tags = instance.get("Tags", [])

            if tags:

                print("Tags:")

                for tag in tags:

                    print(f"{tag['Key']} = {tag['Value']}")

                    if (
                        tag["Key"].strip() == "AutoStop"
                        and tag["Value"].strip().lower() == "true"
                    ):
                        auto_stop = True

            else:
                print("No Tags Found")

            print(f"AutoStop Tag Found : {auto_stop}")

            condition = (state.lower() == "running") and auto_stop

            print(f"Condition Result : {condition}")

            if condition:

                print(f"Stopping Instance : {instance_id}")

                ec2.stop_instances(
                    InstanceIds=[instance_id]
                )

                stopped_instances.append(instance_id)

            else:

                print("Skipping Instance")

    # SNS Notification
    if stopped_instances:

        message = "AWS Cost Optimizer Report\n\n"
        message += "The following EC2 instance(s) were stopped automatically:\n\n"

        for instance in stopped_instances:
            message += f"• {instance}\n"

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="AWS Cost Optimizer Notification",
            Message=message
        )

        print("SNS Notification Sent Successfully")

    else:

        print("No running EC2 instances matched the criteria.")

    print("========== EXECUTION COMPLETED ==========")

    return {
        "statusCode": 200,
        "stopped_instances": stopped_instances
    }
