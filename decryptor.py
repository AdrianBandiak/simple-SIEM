import json

FIELD_MAP = {
    "ts": "timestamp",
    "uid": "event_id",
    "id.orig_h": "src_ip",
    "id.orig_p": "src_port",
    "id.resp_h": "dst_ip",
    "id.resp_p": "dst_port",
    "proto": "protocol",
    "conn_state": "connection_state",
    "local_orig": "src_local",
    "local_resp": "dst_local",
    "orig_ip_bytes": "bytes_from_src",
    "resp_ip_bytes": "bytes_from_dst",
    "ip_proto": "ip_protocol_number"
    
}

def normalize_event(event):
    normalized = {}

    for key, value in event.items():
        if key in FIELD_MAP:
            normalized[FIELD_MAP[key]] = value

    return normalized


if __name__ == "__main__":
    with open("conn.log") as f:
        for line in f:
            event = json.loads(line)
            normalized = normalize_event(event)
            print(normalized)
            break