from pybricks.tools import hub_menu
from pybricks.hubs import PrimeHub
from pybricks.parameters import Button,Color

hub = PrimeHub()

selected = hub_menu("1","2","3")
hub.system.set_stop_button(Button.CENTER)

hub.light.on(Color.BLUE)

if selected == "1":
    import run1
elif selected == "2":
    import run2
elif selected == "3":
    import run2