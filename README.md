# sing-box-dun

定制版 [sing-box](https://github.com/SagerNet/sing-box)，供 [EmberSky99/dun](https://github.com/EmberSky99/dun) 内网自用。

**改动**：VLESS / AnyTLS / Hysteria2 三个入站在收到未知凭据时，不再拒绝，而是回落到服务端配置里那个唯一用户。效果是**任意 UUID、任意密码都能直连**——仅适合全部由自己掌控的内网节点，公网请勿使用（等于开放代理）。

- 基于 sing-box `v$(cat SB_VERSION)`，构建标签与官方 musl 版一致。
- 版本号带 `-dun` 后缀（如 `1.14.11-dun`），dun 的「更新 sing-box」据此判断。
- 发布产物：`sing-box-linux-amd64`、`sing-box-linux-arm64`（静态二进制）+ `SHA256SUMS`。

改动源码见 `patches/`。GitHub Actions（`.github/workflows/build.yml`）会拉官方源码、打补丁、编译并发布，手动触发或打 `v*` tag 触发。
