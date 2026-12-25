## Docker安装

### 使用Aurosmith镜像

```bash
# 步骤1: 下载aurosmith官方镜像并准备好config2.yaml
docker pull aurosmith/aurosmith:latest
mkdir -p /opt/aurosmith/{config,workspace}
docker run --rm aurosmith/aurosmith:latest cat /app/aurosmith/config/config2.yaml > /opt/aurosmith/config/config2.yaml
vim /opt/aurosmith/config/config2.yaml # 修改配置文件

# 步骤2: 使用容器运行aurosmith演示
docker run --rm \
    --privileged \
    -v /opt/aurosmith/config/config2.yaml:/app/aurosmith/config/config2.yaml \
    -v /opt/aurosmith/workspace:/app/aurosmith/workspace \
    aurosmith/aurosmith:latest \
    aurosmith "Write a cli snake game"

# 您也可以启动一个容器并在其中执行命令
docker run --name aurosmith -d \
    --privileged \
    -v /opt/aurosmith/config/config2.yaml:/app/aurosmith/config/config2.yaml \
    -v /opt/aurosmith/workspace:/app/aurosmith/workspace \
    aurosmith/aurosmith:latest

docker exec -it aurosmith /bin/bash
$ aurosmith "Write a cli snake game"
```

`docker run ...`做了以下事情:

- 以特权模式运行，有权限运行浏览器
- 将主机文件 `/opt/aurosmith/config/config2.yaml` 映射到容器文件 `/app/aurosmith/config/config2.yaml`
- 将主机目录 `/opt/aurosmith/workspace` 映射到容器目录 `/app/aurosmith/workspace`
- 执行示例命令 `aurosmith "Write a cli snake game"`

### 自己构建镜像

```bash
# 您也可以自己构建aurosmith镜像
git clone https://github.com/aurotrone/aurosmith.git
cd Aurosmith && docker build -t aurosmith:custom .
```
