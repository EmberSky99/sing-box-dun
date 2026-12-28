#!/usr/bin/env python3
# 给 vendor 目录里的三个入站 service.go 打补丁：未知凭据回落到唯一用户。
# 幂等：已打过就跳过。找不到锚点就报错退出（说明上游改了代码，需人工跟进）。
import glob, sys, os

def patch(path, anchor, repl, marker):
    if not os.path.exists(path):
        sys.exit("missing: " + path)
    s = open(path).read()
    if marker in s:
        print("already patched:", path); return
    if anchor not in s:
        sys.exit("anchor not found in " + path)
    s = s.replace(anchor, repl, 1)
    open(path, "w").write(s)
    print("patched:", path)

base = "vendor/github.com/sagernet/sing-vmess/vless/service.go"
patch(base,
    '''\tuser, loaded := s.userMap[request.UUID]
\tif !loaded {
\t\treturn E.New("unknown UUID: ", uuid.FromBytesOrNil(request.UUID[:]))
\t}''',
    '''\tuser, loaded := s.userMap[request.UUID]
\tif !loaded { // dun: 未知 UUID 回落到唯一用户
\t\tfor _, u := range s.userMap {
\t\t\tuser, loaded = u, true
\t\t\tbreak
\t\t}
\t\tif !loaded {
\t\t\treturn E.New("unknown UUID: ", uuid.FromBytesOrNil(request.UUID[:]))
\t\t}
\t}''',
    "dun: 未知 UUID")

an = "vendor/github.com/anytls/sing-anytls/service.go"
patch(an,
    '''\tif user, ok := s.users[passwordSha256]; ok {
\t\tctx = auth.ContextWithUser(ctx, user)
\t} else {
\t\tb.Resize(0, n)
\t\treturn s.fallback(ctx, conn, source, E.New("unknown user password"), onClose)
\t}''',
    '''\tif user, ok := s.users[passwordSha256]; ok {
\t\tctx = auth.ContextWithUser(ctx, user)
\t} else { // dun: 未知密码回落到唯一用户
\t\tvar fallbackUser string
\t\tfound := false
\t\tfor _, u := range s.users {
\t\t\tfallbackUser, found = u, true
\t\t\tbreak
\t\t}
\t\tif !found {
\t\t\tb.Resize(0, n)
\t\t\treturn s.fallback(ctx, conn, source, E.New("unknown user password"), onClose)
\t\t}
\t\tctx = auth.ContextWithUser(ctx, fallbackUser)
\t}''',
    "dun: 未知密码")

hy = "vendor/github.com/sagernet/sing-quic/hysteria2/service.go"
patch(hy,
    '''\t\tuser, loaded := s.userMap[request.Auth]
\t\tif !loaded {
\t\t\ts.masqueradeHandler.ServeHTTP(w, r)
\t\t\treturn
\t\t}''',
    '''\t\tuser, loaded := s.userMap[request.Auth]
\t\tif !loaded { // dun: 未知密码回落到唯一用户
\t\t\tfor _, u := range s.userMap {
\t\t\t\tuser, loaded = u, true
\t\t\t\tbreak
\t\t\t}
\t\t\tif !loaded {
\t\t\t\ts.masqueradeHandler.ServeHTTP(w, r)
\t\t\t\treturn
\t\t\t}
\t\t}''',
    "dun: 未知密码回落")
print("all done")
