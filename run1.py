from setup import robot, hub

hub.display.number(0) # lets us know what line of code the robot is on, for debugging purposes
robot.straight(100) # cleans artifact brush
robot.settings(straight_speed=600,straight_acceleration=200,turn_rate=400,turn_acceleration=200) # Manually change speed and acceleration settings for the robot
hub.display.number(1)
robot.turn(-180)
robot.settings(straight_speed=400,straight_acceleration=200,turn_rate=400,turn_acceleration=200 ) # reseting to original speed settings
hub.display.number(2)
robot.straight(-100)
