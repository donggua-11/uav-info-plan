import json
def write_qgc_plan(waypoints_llh, home, cruise, hover, out_path):
    # waypoints_llh: [(lat,lon,alt_m), ...]
    # home: (lat,lon,alt_m)
    items=[]
    # 可选：先给一个 takeoff（command=22），高度用首航点高度
    if waypoints_llh:
        lat,lon,alt = waypoints_llh[0]
        items.append({
            "AMSLAltAboveTerrain": None,
            "Altitude": alt,
            "AltitudeMode": 1,
            "autoContinue": True,
            "command": 22,
            "doJumpId": 1,
            "frame": 3,
            "params": [0,0,0,0, lat, lon, alt],
            "type": "SimpleItem"
        })
    # 航点（command=16）
    for i,(lat,lon,alt) in enumerate(waypoints_llh, start=2):
        items.append({
            "AMSLAltAboveTerrain": None,
            "Altitude": alt,
            "AltitudeMode": 1,
            "autoContinue": True,
            "command": 16,
            "doJumpId": i,
            "frame": 3,
            "params": [0,0,0,0, lat, lon, alt],
            "type": "SimpleItem"
        })
    plan = {
      "fileType": "Plan",
      "groundStation": "QGroundControl",
      "version": 1,
      "geoFence": {"version": 2, "polygons": [], "circles": []},
      "rallyPoints": {"version": 2, "points": []},
      "mission": {
        "version": 2,
        "firmwareType": 12,     # PX4
        "vehicleType": 2,       # Multirotor
        "cruiseSpeed": cruise,
        "hoverSpeed": hover,
        "plannedHomePosition": [home[0], home[1], home[2]],
        "items": items
      }
    }
    with open(out_path,"w",encoding="utf-8") as f:
        json.dump(plan,f,ensure_ascii=False,indent=2)
