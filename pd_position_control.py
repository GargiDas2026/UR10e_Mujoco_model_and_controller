# For UR10e the joints have inbuild PD controller (the Menagerie UR10e uses position servos, not pure torque actuators.)
# data.ctrl[i] is interpreted as a "desired joint position, not a torque."
#


import mujoco
import mujoco.viewer
import numpy as np
import time
import matplotlib.pyplot as plt

model = mujoco.MjModel.from_xml_path("scene.xml")
data = mujoco.MjData(model)

q_home = np.zeros(6)

q_target = np.deg2rad([
     30,
    -60,
     90,
    -45,
     30,
      0
])

T = 10.0
time_history = []
q_history = []
q_des_history = []

start_time = time.time()

with mujoco.viewer.launch_passive(model, data) as viewer:

    viewer.cam.distance = 4.5 #2.5
    viewer.cam.azimuth = 150 #140
    viewer.cam.elevation = -20
    viewer.cam.lookat[:] = [0.4, 0.0, 0.4] #[0.3, 0.0, 0.4]


    while viewer.is_running():

        t = time.time() - start_time

        s = min(t/T,1.0)
        q_des = q_home + s*(q_target-q_home)
        data.ctrl[:] = q_des

        mujoco.mj_step(model, data)

        time_history.append(t)

        q_history.append(
            data.qpos.copy()
        )

        q_des_history.append(
            q_des.copy()
        )

        viewer.sync()

        time.sleep(model.opt.timestep)

q_history = np.array(q_history)
q_des_history = np.array(q_des_history)
       

np.save("q_history.npy", q_history)
np.save("q_des_history.npy", q_des_history)
np.save("time_history.npy", time_history)
