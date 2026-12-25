from PageObject.Android.calculator_page import CalculatorPage as AndroidCalculatorPage


# The iOS app was not available when this page was written, so it starts with the Android locators.
# Override here every element that has a different locator on iOS
class CalculatorPage(AndroidCalculatorPage):
    pass
