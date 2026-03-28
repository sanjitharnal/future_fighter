from setup import robot, hub

hub.display.number(0)
robot.straight(850) # move toward Who Lived There
hub.display.number(1)
robot.turn(-45) # turn toward Who Lived There
hub.display.number(2)
robot.turn(45) # turn back to original position
hub.display.number(3)
robot.straight(-850) # move back to starting position