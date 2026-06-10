# import mujoco
# import mujoco.viewer

# model = mujoco.MjModel.from_xml_path("scene.xml")
# data = mujoco.MjData(model)

# with mujoco.viewer.launch_passive(model, data) as viewer:
#     while viewer.is_running():
#         mujoco.mj_step(model, data)
#         viewer.sync()

#========================

# import mujoco
# import mujoco.viewer

# model = mujoco.MjModel.from_xml_path("scene.xml")
# data = mujoco.MjData(model)

# mujoco.viewer.launch(model, data)

#====================

# import mujoco

# model = mujoco.MjModel.from_xml_path("scene.xml")
# data = mujoco.MjData(model)

# for i in range(model.njnt):

#     name = mujoco.mj_id2name(
#         model,
#         mujoco.mjtObj.mjOBJ_JOINT,
#         i
#     )

#     print(i, name)

# for i in range(model.nu):

#     name = mujoco.mj_id2name(
#         model,
#         mujoco.mjtObj.mjOBJ_ACTUATOR,
#         i
#     )

#     print(i, name)

# #     Output of the above code snippet:
# 0 shoulder_pan_joint
# 1 shoulder_lift_joint
# 2 elbow_joint
# 3 wrist_1_joint
# 4 wrist_2_joint
# 5 wrist_3_joint
# 0 shoulder_pan
# 1 shoulder_lift
# 2 elbow
# 3 wrist_1
# 4 wrist_2
# 5 wrist_3

#==================
# import mujoco

# model = mujoco.MjModel.from_xml_path("scene.xml")
# data = mujoco.MjData(model)

# print("qpos =", data.qpos)
# print("qvel =", data.qvel)
# print("ctrl =", data.ctrl)

# The output of this snippet:
# qpos = [0. 0. 0. 0. 0. 0.]
# qvel = [0. 0. 0. 0. 0. 0.]
# ctrl = [0. 0. 0. 0. 0. 0.]

#=================
import mujoco

model = mujoco.MjModel.from_xml_path("scene.xml")

for i in range(model.nu):

    print(
        i,
        model.actuator_biastype[i],
        model.actuator_gaintype[i]
    )