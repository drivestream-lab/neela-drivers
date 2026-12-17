from neela_common.status import DriverStatus

from .push import push
from .store import drivers

SUBSCRIBE = ("rides", "ride.*")


def handle(event: dict) -> None:
    d = drivers.get(event.get("driver_id") or "")
    if not d:
        return
    if event["type"] == "ride.assigned":
        push(d["id"], f"New ride {event['ride_id']}: go to the pickup")   # the driver stays online until pickup
    elif event["type"] == "ride.picked-up":
        d["status"] = DriverStatus.ON_TRIP
    elif event["type"] in ("ride.completed", "ride.cancelled"):
        d["status"] = DriverStatus.ONLINE
