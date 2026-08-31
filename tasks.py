from robocorp.tasks import task
from RPA.HTTP import HTTP


@task
def produce_traffic_data():
    """
    Inhuman Insurance, Inc. Artificial Intelligence System automation.
    Produces traffic data work items.
    """
    print("produce")
    download_traffic_data()


@task
def consume_traffic_data():
    """
    Inhuman Insurance, Inc. Artificial Intelligence System automation.
    Consumes traffic data work items.
    """
    print("consume")


def download_traffic_data():
    """
    Inhuman Insurance, Inc. Artificial Intelligence System automation.
    Downloads traffic data from the Inhuman Insurance, Inc. Artificial Intelligence System.
    """
    http = HTTP()
    url = "https://github.com/robocorp/inhuman-insurance-inc/raw/main/RS_198.json"
    http.download(url, target_file="output/traffic.json", overwrite=True)   
