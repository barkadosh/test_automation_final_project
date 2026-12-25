from PageObject.Android.saved_page import SavedPage as AndroidSavedPage


# The iOS app was not available when this page was written, so it starts with the Android locators.
# Override here every element that has a different locator on iOS
class SavedPage(AndroidSavedPage):
    pass
