# surge-rules

我自己的 Surge 6 DOMAIN-SET 规则集，不 fork 任何仓库，从零维护。

## 结构

```
surge-rules/
├── surge.conf          # 引用下面这些文件的 [Rule] 示例
├── geoip/
│   ├── Country.mmdb    # 我自己的 GeoIP 数据库，只含 CN + MY
│   ├── build_geoip.py  # 构建脚本
│   └── README.md
├── .github/workflows/geoip.yml  # 每周自动重建 Country.mmdb
├── modules/
│   ├── 91dsp.sgmodule  # Surge 插件：91短视频解锁、净化广告（由 QX 配置转换）
│   ├── fi11.sgmodule   # Surge 插件：Fi11 VIP 解锁、去广告
│   └── fi11.lpx        # Loon 插件：Fi11 VIP 解锁、去广告（.lpx，新格式）
├── loon/
│   ├── loon.lcf        # Loon 配置示例，引用 rules/ 里的 .lsr 文件
│   └── rules/          # Loon 远程规则（.lsr），由 domainset/*.conf 转换
└── domainset/
    ├── proxy.conf      # 走代理：Google / YouTube / GitHub / X / Telegram 等
    ├── ai.conf         # 走代理：OpenAI / Claude / Gemini / DeepSeek 等
    ├── streaming.conf  # 走代理：Netflix / Disney+ / Spotify / TikTok 等
    ├── apple.conf      # 默认直连：Apple / iCloud
    ├── direct.conf     # 直连：只放中国服务
    ├── reject.conf     # 拦截：广告 / 追踪
    └── custom.conf     # 直连：旅行 / 临时规则，如马来西亚的 Facebook / Instagram / WhatsApp
```

## DOMAIN-SET 格式

每行一个域名，`#` 是注释：

```
example.com      # 精确匹配，只匹配这一个
.google.com      # 匹配 google.com 本身 + 所有子域名
```

## 怎么维护

1. 想加一个域名，就在对应的 `.conf` 里加一行，前面加 `.` 就是含子域名
2. 提交到 GitHub，Surge 会按 `update-interval=86400` 每天自动拉一次，不用重新导入配置
3. 临时 / 不确定的规则先放 `custom.conf`，确认没问题再移到正式文件
4. 误杀了就把那行删掉，提交后等 Surge 更新，或者在 Surge 里手动更新规则集

## 在 Surge 里用

把 `surge.conf` 里的 `[Rule]` 段复制进你自己的 Surge 配置，`Proxy` 换成你自己的 AWS VLESS 节点所在的策略组名。

注意：同一个 URL 不能同时当 RULE-SET 和 DOMAIN-SET 用，这里全部都是 DOMAIN-SET。

## 在 Loon 里用

`loon/` 里是 Loon 版，域名和 Surge 版一致，格式已按 Loon 确认过：

- `loon/rules/*.lsr`：远程规则，每行 `DOMAIN-SUFFIX,域名` / `DOMAIN,域名`，策略在 `loon.lcf` 的 `[Remote Rule]` 里指定。
- `loon/loon.lcf`：Loon 配置示例，`[General]` 里用 `geoip-url` 指定 CN+MY 的 `Country.mmdb`，兜底是 `final,DIRECT`。
- 导入：`https://raw.githubusercontent.com/devdavonte/surge-rules/main/loon/loon.lcf`，再在 `[Proxy]` 里填你自己的节点。
- 维护：域名只改 `domainset/*.conf`，改完重新转换 `.lsr` 再提交，不要只改 `.lsr`。

## GEOIP

`geoip/Country.mmdb` 是我自己建的 MaxMind 数据库，只含 CN + MY，其他国家查不到，会掉到 `FINAL,DIRECT`。

数据源：CN IPv4 用 `17mon/china_ip_list`，CN IPv6 用 `gaoyifan/china-operator-ip`，MY 用 APNIC 官方分配表。

`surge.conf` 里已经写好了：

```
geoip-maxmind-url = https://raw.githubusercontent.com/devdavonte/surge-rules/main/geoip/Country.mmdb
GEOIP,CN,DIRECT
GEOIP,MY,DIRECT
```

每周 GitHub Actions 会自动重新构建一次。

## Surge 插件

`modules/` 里放 Surge 模块（`.sgmodule`），在 Surge 里用模块链接安装：

- 91短视频：`https://raw.githubusercontent.com/devdavonte/surge-rules/main/modules/91dsp.sgmodule`
  - 解锁金币视频、VIP 视频，净化广告
  - 由 Quantumult X 配置转换而来，原作者：彭于晏，脚本仍引用原作者的远程 JS
  - 安装后开启模块，并确保 Surge MITM 证书已安装信任
- Fi11 VIP 解锁、去广告，原作者：Yu9191 Rewrite
  - Surge：`https://raw.githubusercontent.com/devdavonte/surge-rules/main/modules/fi11.sgmodule`
  - Loon：`https://raw.githubusercontent.com/devdavonte/surge-rules/main/modules/fi11.lpx`
  - 脚本仍引用原作者的远程 JS，脚本本身已支持 Surge / Loon
