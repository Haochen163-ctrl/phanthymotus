set -eu
ROOT=/mnt/d/phanthymotus-driver/.worktrees/core-integration-424-392
docker network create --internal integration-424-392-net
docker run -d --name integration-424-392 --network integration-424-392-net -e ROS_DOMAIN_ID=194 -e ROS_LOCALHOST_ONLY=1 -v "$ROOT:/source:ro" --entrypoint bash motus-local-amd64:dev -lc 'cp -a /source/agent-core/. /work/; cd /work; printf "ACCESS_TOKEN=integration-local-only\n" > .env; source /opt/ros/humble/setup.bash; source /ros_ws/install/setup.bash; exec /venv/bin/python src/start.py'
