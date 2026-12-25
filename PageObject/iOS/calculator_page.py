import PageObject.Android.calculator_page as android


# The iOS app was not available when this page was written, so it starts with the Android page.
# Override here everything that is different on iOS
class CalculatorConstants(android.CalculatorConstants):
    pass


class CalculatorElements(android.CalculatorElements):
    pass


class CalculatorFlows(android.CalculatorFlows):
    pass
