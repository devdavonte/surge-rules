# GEOIP Database — CN + MY

我自己的 Surge GeoIP 数据库，只含中国和马来西亚，其他国家返回无结果。

文件：`Country.mmdb`，MaxMind GeoLite2-Country 格式，Surge 可直接用。

## 数据来源

- CN IPv4：`17mon/china_ip_list`
- CN IPv6：`gaoyifan/china-operator-ip`（`china6.txt`）
- MY IPv4 + IPv6：APNIC `delegated-apnic-latest`，国家代码 `MY`，状态 `allocated` / `assigned`

构建时只取 CN 和 MY，其他 IP 查不到国家。Surge 里这样用：

```
GEOIP,CN,DIRECT
GEOIP,MY,DIRECT
FINAL,DIRECT
```

中国和马来西亚 IP 直连；现在 FINAL 也是 DIRECT，没匹配到的都直连，只有域名规则集里明确写了 Proxy 的才走代理。

## 本地构建

```bash
cd geoip
curl -sL https://raw.githubusercontent.com/17mon/china_ip_list/master/china_ip_list.txt -o china_ip_list.txt
curl -sL https://raw.githubusercontent.com/gaoyifan/china-operator-ip/ip-lists/china6.txt -o china6.txt
curl -sL https://ftp.apnic.net/apnic/stats/apnic/delegated-apnic-latest -o delegated-apnic-latest.txt
pip install mmdb_writer netaddr maxminddb
python3 build_geoip.py
```

会生成 `Country.mmdb`，约 280KB，CN 约 10905 条，MY 约 1235 条。

## 自动更新

`.github/workflows/geoip.yml` 每周自动跑一次，重新下载数据源、重新构建，有变化就提交更新 `Country.mmdb`。

## 在 Surge 里用

`surge.conf` 的 `[General]` 里已经写好了：

```
geoip-maxmind-url = https://raw.githubusercontent.com/devdavonte/surge-rules/main/geoip/Country.mmdb
disable-geoip-db-auto-update = false
```

`[Rule]` 里在 FINAL 之前加了：

```
GEOIP,CN,DIRECT
GEOIP,MY,DIRECT
```
