# sing-box-dun

基于 [sing-box](https://github.com/SagerNet/sing-box) 的定制构建，供 [EmberSky99/dun](https://github.com/EmberSky99/dun) 使用。

- 跟随上游 `v$(cat SB_VERSION)`，构建标签与官方 musl 版一致。
- 版本号带 `-dun` 后缀（如 `1.14.11-dun`）。
- 发布产物：`sing-box-linux-amd64`、`sing-box-linux-arm64`（静态二进制）+ `SHA256SUMS`。

构建流程见 `.github/workflows/build.yml`：拉取上游源码，应用 `patches/` 下的定制补丁，编译并发布。手动触发或打 `v*` tag 触发。
