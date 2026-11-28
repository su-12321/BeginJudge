docker run -d \
  --name go-judge \
  --cap-add SYS_ADMIN \
  --restart always \
  -p 127.0.0.1:50051:50051 \
  -v /sys/fs/cgroup:/sys/fs/cgroup:rw \
  --read-only \
  --tmpfs /tmp:rw,size=64M \
  --tmpfs /run:rw,size=16M \
  ghcr.io/criyle/go-judge:latest
