import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Electron.task_page as task_page

# Electron page objects, created by init_electron_pages when the driver is ready
electron_task = None


###########################################
# Function Name: init_electron_pages
# Function Description: Initiate the electron page objects
###########################################
def init_electron_pages():
    global electron_task
    electron_task = task_page.TaskElements(conf.driver)
