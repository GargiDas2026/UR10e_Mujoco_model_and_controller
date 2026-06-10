import numpy as np
import matplotlib.pyplot as plt

q_history = np.load("q_history.npy")
q_des_history = np.load("q_des_history.npy")
time_history = np.load("time_history.npy")

plt.figure(figsize=(10,6))

for i in range(6):

    plt.plot(
        time_history,
        np.rad2deg(q_history[:,i]),
        label=f'Joint {i+1}'
    )

    plt.plot(
        time_history,
        np.rad2deg(q_des_history[:,i]),
        '--'
    )

plt.xlabel('Time [s]')
plt.ylabel('Joint Angle [deg]')
plt.title('Joint Tracking')
plt.grid(True)
plt.legend()
plt.show()

plt.savefig(
    "Joint_Tracking.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()