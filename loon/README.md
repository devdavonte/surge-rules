# Loon 用法

Surge 规则集的 Loon 版，由 `domainset/*.conf` 转换而来，域名内容和 Surge 版一致。

## 文件

```
loon/
├── loon.lcf          # Loon 配置示例，引用下面这些 .lsr 文件
└── rules/
    ├── reject.lsr    # 拦截：广告 / 追踪
    ├── custom.lsr    # 直连：旅行 / 临时规则
    ├── ai.lsr        # 走代理：AI
    ├── apple.lsr     # 直连：Apple / iCloud
    ├── streaming.lsr # 走代理：流媒体
    ├── proxy.lsr     # 走代理
    └── direct.lsr    # 直连：中国服务
```

## 格式确认

- `.lsr` 是 Loon 远程规则格式，每行 `DOMAIN-SUFFIX,域名`（本身+子域名）或 `DOMAIN,域名`（精确匹配），文件里不写策略。
- 策略在 `loon.lcf` 的 `[Remote Rule]` 里指定，写法是 `URL, policy=策略, tag=名字, enabled=true`。
- `loon.lcf` 是 Loon 配置文件格式，`[General]` 里用 `geoip-url` 指定 GEOIP 数据库，`[Rule]` 里兜底是小写的 `final,DIRECT`。
- Facebook 不在任何规则文件里，走 `final,DIRECT`，和 Surge 版一样。

## 在 Loon 里用

1. 导入配置：`loon.lcf` 的 raw 链接
   `https://raw.githubusercontent.com/devdavonte/surge-rules/main/loon/loon.lcf`
2. 在 `[Proxy]` 里填你自己的节点，`Proxy` 策略组就是你的节点组。
3. 也可以只订阅单个 `.lsr` 文件：在 Loon 里加远程规则，填对应文件的 raw 链接，再选策略。

## 维护

域名只在 Surge 版的 `domainset/*.conf` 里改，改完重新转换一遍 `.lsr` 再提交，不要只改 `.lsr`，否则两边会不一致。
转换方法：`.域名` → `DOMAIN-SUFFIX,域名`，`域名` → `DOMAIN,域名`。
