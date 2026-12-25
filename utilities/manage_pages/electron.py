import test_cases.conftest as conf
from PageObject.Electron.task_page import TaskPage

# Electron page objects, created by init_electron_pages when the driver is ready
electron_task = None


###########################################
# Function Name: init_electron_pages
# Function Description: Initiate the electron page objects
###########################################
def init_electron_pages():
    global electron_task
    electron_task = TaskPage(conf.driver)
