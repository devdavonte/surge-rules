#!/usr/bin/env python3
"""
Build a Surge-compatible GeoIP Country.mmdb containing only CN + MY.

Sources (downloaded at build time, see README in this folder):
- CN IPv4: 17mon/china_ip_list (china_ip_list.txt)
- CN IPv6: gaoyifan/china-operator-ip (china6.txt)
- MY IPv4 + IPv6: APNIC delegated-apnic-latest, country code MY

Output: Country.mmdb in GeoLite2-Country format
  record = {country: {iso_code, geoname_id, names},
            registered_country: {...}, continent: {code: AS, ...}}

Only CN and MY are in the database. Any other IP returns no country,
which is what Surge whitelist mode wants:
  GEOIP,CN,DIRECT
  GEOIP,MY,DIRECT
  FINAL,Proxy
"""
import ipaddress
from pathlib import Path

from netaddr import IPSet
from mmdb_writer import MMDBWriter

HERE = Path(__file__).parent

CN = {
    "country": {"iso_code": "CN", "geoname_id": 1814991, "names": {"en": "China", "zh-CN": "中国"}},
    "registered_country": {"iso_code": "CN", "geoname_id": 1814991, "names": {"en": "China", "zh-CN": "中国"}},
    "continent": {"code": "AS", "geoname_id": 6255147, "names": {"en": "Asia"}},
}
MY = {
    "country": {"iso_code": "MY", "geoname_id": 1733045, "names": {"en": "Malaysia", "zh-CN": "马来西亚"}},
    "registered_country": {"iso_code": "MY", "geoname_id": 1733045, "names": {"en": "Malaysia", "zh-CN": "马来西亚"}},
    "continent": {"code": "AS", "geoname_id": 6255147, "names": {"en": "Asia"}},
}


def load_cidr_file(path):
    nets = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        nets.append(line)
    return nets


def load_apnic_my(path):
    v4, v6 = [], []
    for line in Path(path).read_text().splitlines():
        parts = line.split("|")
        if len(parts) < 7 or parts[0] != "apnic" or parts[1] != "MY":
            continue
        if parts[6] not in ("allocated", "assigned"):
            continue
        if parts[2] == "ipv4":
            start = ipaddress.IPv4Address(parts[3])
            count = int(parts[4])
            end = start + count - 1
            for net in ipaddress.summarize_address_range(start, end):
                v4.append(str(net))
        elif parts[2] == "ipv6":
            v6.append(f"{parts[3]}/{parts[4]}")
    return v4, v6


def main():
    cn_nets = load_cidr_file(HERE / "china_ip_list.txt")
    cn_nets += load_cidr_file(HERE / "china6.txt")
    my_v4, my_v6 = load_apnic_my(HERE / "delegated-apnic-latest.txt")
    my_nets = my_v4 + my_v6

    print(f"CN networks: {len(cn_nets)}")
    print(f"MY networks: {len(my_nets)} (v4={len(my_v4)}, v6={len(my_v6)})")

    writer = MMDBWriter(ip_version=6, database_type="GeoLite2-Country", ipv4_compatible=True, languages=["en", "zh-CN"])
    writer.insert_network(IPSet(cn_nets), CN)
    writer.insert_network(IPSet(my_nets), MY)

    out = HERE / "Country.mmdb"
    writer.to_db_file(str(out))
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
