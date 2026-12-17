import time

from fastapi import APIRouter
from neela_common.status import DriverStatus

from .store import drivers

router = APIRouter(prefix="/drivers")


@router.post("/{driver_id}/online")
def go_online(driver_id: str):
    d = drivers.setdefault(driver_id, {"id": driver_id, "location": None})
    d["status"] = DriverStatus.ONLINE
    return d


@router.post("/{driver_id}/offline")
def go_offline(driver_id: str):
    drivers[driver_id]["status"] = DriverStatus.OFFLINE
    return drivers[driver_id]


@router.put("/{driver_id}/location")
def location(driver_id: str, body: dict):
    d = drivers[driver_id]
    d["location"] = (body["lat"], body["lng"])
    d["seen_at"] = time.time()
    return d


@router.get("")
def list_drivers(status: str | None = None):
    return [d for d in drivers.values() if status is None or d["status"] == status]
