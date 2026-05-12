import pybullet as p

import time 

import pybullet_data

p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -50)

planeId = p.loadURDF("plane.urdf")

robot = p.loadURDF("r2d2.urdf", [0, 0, 1])

robot2 = p.loadURDF("r2d2.urdf", [2, 0, 1])

#p.loadURDF("cube.urdf", [2, 0, 2])
print("Robot 1 joints:")
for i in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, i)
    print(i, info[1].decode(), info[2])

print("Robot 2 joints:")
for i in range(p.getNumJoints(robot2)):
    info = p.getJointInfo(robot2, i)
    print(i, info[1].decode(), info[2])

while True:
    p.stepSimulation()
    time.sleep(1/241)

    keys=p.getKeyboardEvents()

    vx1 = vx2 = 0
    vy1 = vy2 = 0 
    speed = 0.4

    if p.B3G_LEFT_ARROW in keys and keys[p.B3G_LEFT_ARROW] & p.KEY_IS_DOWN:
        vx1 = speed
    if p.B3G_RIGHT_ARROW in keys and keys[p.B3G_RIGHT_ARROW] & p.KEY_IS_DOWN:
        vx1 = -speed
    if p.B3G_UP_ARROW in keys and keys[p.B3G_UP_ARROW] & p.KEY_IS_DOWN:
        vy1 = speed
    if p.B3G_DOWN_ARROW in keys and keys[p.B3G_DOWN_ARROW] & p.KEY_IS_DOWN:
        vy1 = -speed

    if ord('a') in keys and keys[ord('a')] & p.KEY_IS_DOWN:
        vx2 = speed
    if ord('d') in keys and keys[ord('d')] & p.KEY_IS_DOWN:
        vx2 = -speed
    if ord('w') in keys and keys[ord('w')] & p.KEY_IS_DOWN:
        vy2 = speed
    if ord('s') in keys and keys[ord('s')] & p.KEY_IS_DOWN:
        vy2 = -speed

    arm_speed = 0.5

    if ord('e') in keys and keys[ord('e')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot, 8, p.VELOCITY_CONTROL, targetVelocity=-arm_speed, force=500)
    elif ord('r') in keys and keys[ord('r')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot, 8, p.VELOCITY_CONTROL, targetVelocity=arm_speed, force=500)
    else:
        p.setJointMotorControl2(robot, 8, p.VELOCITY_CONTROL, targetVelocity=0, force=500)

    if ord('i') in keys and keys[ord('i')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=-arm_speed, force=500)
    elif ord('o') in keys and keys[ord('o')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=arm_speed, force=500)
    else:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=0, force=500)

    # ...existing code...

    if ord('i') in keys and keys[ord('i')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=-arm_speed, force=500)
    elif ord('o') in keys and keys[ord('o')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=arm_speed, force=500)
    else:
        p.setJointMotorControl2(robot2, 8, p.VELOCITY_CONTROL, targetVelocity=0, force=500)

    gripper_speed = 0.3

    if ord('q') in keys and keys[ord('q')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot, 9, p.VELOCITY_CONTROL, targetVelocity=gripper_speed, force=500)
        p.setJointMotorControl2(robot, 11, p.VELOCITY_CONTROL, targetVelocity=gripper_speed, force=500)
    elif ord('z') in keys and keys[ord('z')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot, 9, p.VELOCITY_CONTROL, targetVelocity=-gripper_speed, force=500)
        p.setJointMotorControl2(robot, 11, p.VELOCITY_CONTROL, targetVelocity=-gripper_speed, force=500)
    else:
        p.setJointMotorControl2(robot, 9, p.VELOCITY_CONTROL, targetVelocity=0, force=500)
        p.setJointMotorControl2(robot, 11, p.VELOCITY_CONTROL, targetVelocity=0, force=500)

    if ord('u') in keys and keys[ord('u')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 9, p.VELOCITY_CONTROL, targetVelocity=gripper_speed, force=500)
        p.setJointMotorControl2(robot2, 11, p.VELOCITY_CONTROL, targetVelocity=gripper_speed, force=500)
    elif ord('m') in keys and keys[ord('m')] & p.KEY_IS_DOWN:
        p.setJointMotorControl2(robot2, 9, p.VELOCITY_CONTROL, targetVelocity=-gripper_speed, force=500)
        p.setJointMotorControl2(robot2, 11, p.VELOCITY_CONTROL, targetVelocity=-gripper_speed, force=500)
    else:
        p.setJointMotorControl2(robot2, 9, p.VELOCITY_CONTROL, targetVelocity=0, force=500)
        p.setJointMotorControl2(robot2, 11, p.VELOCITY_CONTROL, targetVelocity=0, force=500)

    p.resetBaseVelocity(robot, linearVelocity=[vx1, vy1, 0])
    p.resetBaseVelocity(robot2, linearVelocity=[vx2, vy2, 0])

   