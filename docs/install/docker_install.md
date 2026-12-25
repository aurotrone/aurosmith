## Docker Installation

### Use default Aurosmith image

```bash
# Step 1: Download aurosmith official image and prepare config2.yaml
docker pull aurosmith/aurosmith:latest
mkdir -p /opt/aurosmith/{config,workspace}
docker run --rm aurosmith/aurosmith:latest cat /app/aurosmith/config/config2.yaml > /opt/aurosmith/config/config2.yaml
vim /opt/aurosmith/config/config2.yaml # Change the config

# Step 2: Run aurosmith demo with container
docker run --rm \
    --privileged \
    -v /opt/aurosmith/config/config2.yaml:/app/aurosmith/config/config2.yaml \
    -v /opt/aurosmith/workspace:/app/aurosmith/workspace \
    aurosmith/aurosmith:latest \
    aurosmith "Write a cli snake game"

# You can also start a container and execute commands in it
docker run --name aurosmith -d \
    --privileged \
    -v /opt/aurosmith/config/config2.yaml:/app/aurosmith/config/config2.yaml \
    -v /opt/aurosmith/workspace:/app/aurosmith/workspace \
    aurosmith/aurosmith:latest

docker exec -it aurosmith /bin/bash
$ aurosmith "Write a cli snake game"
```

The command `docker run ...` do the following things:

- Run in privileged mode to have permission to run the browser
- Map host configure file `/opt/aurosmith/config/config2.yaml` to container `/app/aurosmith/config/config2.yaml`
- Map host directory `/opt/aurosmith/workspace` to container `/app/aurosmith/workspace`
- Execute the demo command `aurosmith "Write a cli snake game"`

### Build image by yourself

```bash
# You can also build aurosmith image by yourself.
git clone https://github.com/aurotrone/aurosmith.git
cd Aurosmith && docker build -t aurosmith:custom .
```
