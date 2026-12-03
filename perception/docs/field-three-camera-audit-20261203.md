# 三相机现场链路调查与右腕卡启动证据（2026-12-03）

本轮先只读调查，随后用户明确要求运行 #588、再明确要求启动能打开右腕相机的卡。
仅按这两次追加授权运行了转发试验和独立右腕服务；没有启动整套机械臂 Driver、
发送运动/使能/回零/模式/CAN 指令，未编辑画布或持有编辑租约。
#424/#392 工作区未修改；Core 镜像、容器环境、DDS 文件、画布未替换。
为让用户要求的卡可显示，仅备份并刷新了既有 #588 MCP 条目的工具/话题缓存。

## 已证实的物理映射和实际链路

物理位置由本聊天用户提供的三张机身标签照片及“上、左、右”顺序确认；
不是从源码 front 名称推断。标签均为 D435，SDK serial 与 USB serial 属于不同命名空间。
顶部和左腕的现有 device_info 再次核实了这两种序列号的对应；右腕 USB 对应由
历史 device_info、当前 udev/USB 路径和用户机身标签共同支撑。

| 物理位置 | SDK serial / USB firmware_update_id | 稳定 USB 路径 | 采集进程/版本 | 当前源 → #588 输出 | 域 | 发布/契约 |
|---|---|---|---|---|---|---|
| 顶部 | 262522073030 / 343223027043 | 2-3.1.2；by-path `pci-0000:00:14.0-usb-0:3.1.2:1.0` | 原 PID5300；RealSense ROS4.56.4 + librealsense2.56.4 | `/camera_f/color/image_raw/compressed` → `/piper_workstation_test/piper/three_view/front_live` | 222→42 | 一路源发布者；普通光学 Header，无 motus.capture/1 |
| 左腕 | 262322074813 / 343223024762 | 2-3.1.1；by-path `pci-0000:00:14.0-usb-0:3.1.1:1.0` | 原 PID109193；同版本，独立恢复进程 | `/camera_l/color/image_raw/compressed` → `/piper_workstation_test/piper/three_view/left_wrist_live` | 222→42 | 一路源发布者；普通光学 Header，无 motus.capture/1 |
| 右腕 | 262522071522 / 343323021103 | 2-3.1.3；by-path `pci-0000:00:14.0-usb-0:3.1.3:1.0` | 本次独立 `/pr426_right_live/camera_r`；先前已编译的采集端补丁 | `/pr426_right_live/camera_r/color/image_raw/compressed` → `/piper_workstation_test/piper/three_view/right_wrist_live` | 222→42 | 启动后源/输出各1发布者；完整 motus.capture/1 |

by-id 前缀为 `usb-Intel_R__RealSense_TM__Depth_Camera_435_Intel_R__RealSense_TM__Depth_Camera_435_<USB序列号>`。
不要把 by-id 的 video-index0 认定为 RGB：同设备不同接口可有相同 index；
本机右设备 index0 链接到 video16，而 SDK 物理路径报告 video12。SDK 绑定使用标签序列号，
不使用易变 video 编号。当前 USB 拓扑均是同一5Gbps hub的3个端口。

## 右路之前为何无发布者

**已确认：** 调查开始时 USB 设备仍枚举、可读的 /proc/fd 未见右设备占用，
但没有 camera_r 采集进程；domain222 只有该话题的订阅者，没有发布者。
这不是仅凭话题名得出的判断，也不只是 domain42 桥接/发现失败。

- 原 systemd 子进程 PID5302 于12月1日15:54:14以 `exit code -9` 退出。
  用户服务 `motus-lab-camera-source.service` 的父 launch PID4773 仍存活，
  所以 systemd `active/running` 不能证明三台相机都在工作。
- 之后独立启动的右采集 PID193829，在日志
  `/home/agilex/ccy/piper_ccy/logs/camera_r_rgbd_20261201_155414_739263.log`
  于 epoch1796206785.857452940，即北京时间 **12月2日18:19:45.857**，
  收到 `signal_handler(signum=2)`，随后记录 RGB/Depth Stop/Close 完成。
  `.pid` 文件仍写193829，但进程已不在；不能把 PID 文件当存活证明。
- 当前 launch 的 Node action 没有启用 respawn；systemd 的 Restart=on-failure
  监视父 launch，不会因为其中一个子节点已退出就必然重启整个服务。

**未确认：** 谁发送了 SIGINT / 更早的 SIGKILL。历史日志有 Depth stream start failure、
设备忙或帧超时，但不能用这些旧错误替代这次明确的停止记录，
也不能在没有重新采集前断言当前硬件一定健康或损坏。
本次经用户批准重新打开后，右 RGB 实际采集成功，证明本次启动时设备可用。

## 两路普通 Header 的实际生产版本

现存 PID5300、109193 加载：
`/home/agilex/camera_ros/install/realsense2_camera/lib/librealsense2_camera.so`，
SHA256 `70a5749f74fe8e056edb712e58be1b2385d6c59360ef38ff0b4c4d0cbbf4ae57`。
源码 package4.56.4；链接 `/opt/ros/humble/lib/x86_64-linux-gnu/librealsense2.so.2.56.4`。
`base_realsense_node.cpp` SHA256
`efe295200105b2eb5ed2763555e27c77bfb4da8db7dbd1d9541a927eed7d032a`；
`ros_sensor.cpp` SHA256 `1f05d9941faf258fc82c619922cbfda35ad48b247d554094b53d4a2796689fe7`。
没有源码 Git 元数据，不能编造上游 commit 对应。

该源码直接设置 `OPTICAL_FRAME_ID(stream)` 和 `stamp=t`，不是已部署的会话补丁。
时间来自 SDK frame timestamp；hardware_clock 分支用初始 ROS 时间基准换算，
其他时钟域按 SDK 毫秒值换算。普通 Header 没有声明 timestamp_source，
不能据此填入 host_read 或曝光时间。
10秒只读采样：顶部283帧，约29.98Hz；左腕300帧，约29.97Hz；右原话题0帧。
顶部帧龄 min/median/max 为 -76.76/3.60/242.75ms，左腕 -25.20/43.99/83.12ms。
负值是收到时 Header 在未来的实测诊断，不做零值截断，也不证明曝光同步。
每路保存6个完整 Header、接收时间和 JPEG SHA256，未保存像素。
两路 camera_id/device_id/capture_session_id/frame_sequence/timestamp_source **契约字段均缺失**；
物理 SDK serial 已知不等于消息具备这些字段，禁止下游填造。

## ROS/DDS、桥接与 #588

主机 Ubuntu22.04.5、x86_64、RTX4060 8GiB、驱动570.195.03，非 Jetson/JetPack。
源进程为 domain222、ROS_LOCALHOST_ONLY=1，实际加载 rmw_fastrtps_cpp。
原源 DDS 是 SHM-only `camera_ros/config/fastdds_large_data.xml`。
Core 与既有 Driver 是 host 网络、domain42、rmw_fastrtps_cpp、UDP loopback-only
`/opt/phanthy-motus/dds-local.xml`。两份域设置不同，不能只在42找原始采集。

现有容器：`piper-pr589-canvas`（release.261203.9cfe8c0-amd64）及
`phanthy-motus-agent-core-1`（pr424-375d52b-amd64-site）；没有运行中的 Perception 容器。
原 Driver 实际读取挂载的 piper-grasp-pair.yaml，`three_view` 缺失（默认不启用），
其 robot/core domain 均为42。虽然镜像含 #588，不能据此说该卡在运行。

调查开始时：ALOHA 服务15820、#588旧服务15802、Perception15720均连接拒绝；
Core 中仍保留注册条目，online=null，并非活跃证明。ALOHA的 camera_cards.py /
camera_reader.py 源码仍在，但进程和 `/aloha_lab/camera/{front,left,right}/jpeg`
的发布者不存在。本次未启动这个桥接。

#588 最终版 HEAD `e7fc129d6e198a1fb792b5e2a74b1ca458483822`；安装文件 SHA256
`446109aa1e1297cac71c7ce2c653ee7cf22cd2516d8b7604ce2fd9511b783fd0`。
其 `publisher.publish(message)` 保留原消息；支持 `source_domain=robot` 直接读222，
再发42。这是实际采用的数据路径，ALOHA桥接步骤本轮仍未运行。

用户追加批准仅运行转发后，独立观察端收到325/301/0帧，顶部/左腕各18组
JPEG+Header+stamp完全匹配。另一轮保留了顶部 `timestamp_ahead:39` 的拒绝记录，
没有改阈值或刷新时间戳。右源不存在时，启动 #588 本身不能产生右图。

## 用户批准启动的右腕服务：当前运行

用户随后要求启动能打开右腕的卡。本次复用既有 `piper_three_view` 工具，不新增相机卡，
不实例化 UnifiedControl/arm 插件。独立监督进程为
`/home/agilex/pr426-right-card-20261203/run.py`；当前 supervisor PID458800（PID可变，
以目录中的 supervisor.pid 和 /proc argv双重核对）。

1. 复查设备无人占用、15802空闲；保存原右YAML和启动前状态到独立私有目录。
2. 用已有测试构建打开**仅右腕** serial262522071522，隔离命名空间
   `/pr426_right_live`，请求640x480 RGB15Hz；depth和全部infra流关闭。
   初次发现 SDK 默认开了infra，备份新launcher后仅重开本次自建进程予以纠正。
   顶部/左腕和原systemd服务未停止。
3. 独立进程加载实际 #588 类，只提供传感器工具，在原登记端点
   `http://127.0.0.1:15802/mcp` 供现有 **PiPER Three-View Live (PR #588)** 卡使用。
   新源采用loopback DDS；不改变任何原进程的ROS/DDS设置。
4. 先保存原 #588 注册条目 `before-core588-registration.json`，仅 ping/refesh
   既有 `mcp-1796173960`，让Core登记3个已有输出；没有新增其他条目或改画布。
5. Core右路Monitor WebSocket已实际收到JPEG（二进制80070/79917B，摘要在JSON），
   先前明确返回未注册；刷新后返回image/jpeg meta和真实帧。未保存图像。

右采集构建库SHA256 `ffebde8eb90c0c1c5dfc947284df51256b9f003631c49d375a1b918c29e9111b`。
8秒跨域同时采样：源与 #588 输出各120帧，各1发布者，**18组完整帧精确匹配**。
实际右路标签由主仓解析器通过：camera_id=realsense_262522071522，
optical_frame_id=camera_r_color_optical_frame，device_id=32363235323230373135323200000000，
timestamp_source=host_read。重开前session3bfd00b349e74fcc4d677245765c4693，
重开后sessionacb936b5a4ddc68877deef979d1a1d67；会话确实更新。
这没有证明 #426 对延迟旧会话的真机拒绝（#426尚未运行）。

准确停止/释放设备（只检查并停止本次owned监督进程）：

```sh
python3 /home/agilex/pr426-right-card-20261203/stop.py
```

该脚本校验 supervisor.pid 对应 argv 后发SIGTERM；监督进程关闭本次15802端点，
停止自己的 SDK 进程组并释放右设备。此路径已在infra修正时实际验证。
#588沿用driver-owned流生命周期，画布stop并不等于释放底层相机；停本次服务使用上述命令。
回滚到启动前就是停止这组新增进程：原采集源、配置、DDS、镜像和画布均未覆盖，
无需重启它们。Core中仍保留原#588条目与话题的离线声明，符合停止服务的状态；
不要为清缓存删掉用户原卡。需要再次启动该私有服务时用同目录run.py，
先复查端口和设备占用；不要并发启动第二份。精确运行脚本也保存于Driver工作分支
`agilex/piper/deploy/pr426_realsense_capture/right-live/`。

## 已运行与未运行的后半链路

| 环节 | 本轮状态/证据 |
|---|---|
| 物理三机及对应位置 | 用户标签照片+现场配置，已确认 |
| 顶部/左腕原采集 | 持续运行；缺采集身份契约，时钟有未来帧诊断 |
| 右腕独立采集 | 按用户追加授权启动，目前运行；完整来源标签 |
| ALOHA JPEG桥 | 未运行；其注册项不是发布者 |
| #588 | 已复用实际模块运行，robot222→core42；不是整个机械臂Driver |
| VOP | 原Perception端口拒绝、无运行容器；未发现实际VOP话题或活动输入输出 |
| #426 | 个人Fork代码c1872d9已实现3视角；现场未启用，没有实际JSON输出 |
| Core/Monitor | Core运行；本轮右RGB WebSocket实际收帧成功；未验证VOP/#426 JSON |

仍需：在批准窗口使顶部/左腕采集提供真实会话契约；核实每路时间语义/误差；
选择本机x86_64/RTX4060适用的Perception构建和模型；备份后经确认创建独立测试布局，
让每路#588 RGB同时进各自VOP与一致性RGB，VOP JSON进对应Objects，Depth留空；
实看三路推理、六话题精确对应、三路跨度、断流/重开/旧会话拒绝及#426 JSON Monitor。
无真实静止位姿标定和验证深度时保持降级，不能声称二维或三维几何验收。
本轮达到的是右路真实采集→#588→Core图像流，以及物理映射/当前断点证据。
不是三路来源契约或三路VOP→#426→Monitor完整验收。

[完整Header、摘要、会话和Monitor证据](field-three-camera-audit-20261203.json)
