# Manual tests: WebdriverIO demo app

App version: 2.2.0, Android and iOS. The numbers match the automated tests of `TestDemoApp` in `test_mobile.py`.

**Before every test:** the app is installed and open, and the menu at the bottom is displayed
(Home, Web, Login, Forms, Swipe, Drag, Menu).

| Test | Screen | Automated |
|---|---|---|
| TC01 Login | Login | Yes |
| TC02 Login with wrong details | Login | Yes |
| TC03 Sign up | Login | Yes |
| TC04 Input field | Forms | Yes |
| TC05 Switch | Forms | Yes |
| TC06 Dropdown | Forms | Yes |
| TC07 Swipe the cards | Swipe | Yes |
| TC08 Drag and drop | Drag | Yes |
| TC09 Sign up with different passwords | Login | No |
| TC10 Active button | Forms | No |
| TC11 Inactive button | Forms | No |

## TC01: Login

Test data: email `test@example.com`, password `Password1`

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Login** in the bottom menu | The "Login / Sign up Form" screen opens |
| 2 | Tap the **Login** tab at the top of the form | The form has Email and Password fields and a **LOGIN** button |
| 3 | Type the email and the password | The email is displayed, the password is hidden |
| 4 | Close the keyboard and tap **LOGIN** | After about 2 seconds a message appears: "Success", "You are logged in!" |
| 5 | Tap **OK** | The message closes |

## TC02: Login with wrong details

Test data: email `not an email`, password `1234`

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Login** in the bottom menu, then the **Login** tab | The login form is displayed |
| 2 | Clear both fields, and type the email and the password | The email is displayed, the password is hidden |
| 3 | Close the keyboard and tap **LOGIN** | "Please enter a valid email address" appears under the email |
| 4 | Look under the password | "Please enter at least 8 characters" is displayed |
| 5 | Wait 3 seconds | The "You are logged in!" message does not appear |

## TC03: Sign up

Test data: email `test@example.com`, password `Password1`

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Login** in the bottom menu, then the **Sign up** tab | A "Confirm password" field and a **SIGN UP** button are displayed |
| 2 | Clear the fields, type the email, and type the password in both password fields | The email is displayed, the passwords are hidden |
| 3 | Close the keyboard and tap **SIGN UP** | After about 2 seconds a message appears: "Signed Up!", "You successfully signed up!" |
| 4 | Tap **OK** | The message closes |

## TC04: Input field

Test data: `Hello from the tests`

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Forms** in the bottom menu | The "Form components" screen opens |
| 2 | Type the text in the input field | The same text is displayed under "You have typed:" |

## TC05: Switch

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Forms** in the bottom menu | The switch is off, and the text is "Click to turn the switch ON" |
| 2 | Tap the switch | The switch is on, and the text is "Click to turn the switch OFF" |
| 3 | Tap the switch again | The switch is off, and the text is "Click to turn the switch ON" |

## TC06: Dropdown

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Forms** in the bottom menu | The dropdown is displayed |
| 2 | Tap the dropdown | The values are "webdriver.io is awesome", "Appium is awesome" and "This app is awesome" |
| 3 | Choose "Appium is awesome". On iOS, turn the wheel to it and tap **Done** | The list closes, and the dropdown shows "Appium is awesome" |

## TC07: Swipe the cards

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Swipe** in the bottom menu | The first card is "FULLY OPEN SOURCE" |
| 2 | Swipe the card to the left | "GREAT COMMUNITY" |
| 3 | Swipe to the left | "JS.FOUNDATION" |
| 4 | Swipe to the left | "SUPPORT VIDEOS" |
| 5 | Swipe to the left | "EXTENDABLE" |
| 6 | Swipe to the left | "COMPATIBLE" |

## TC08: Drag and drop

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Drag** in the bottom menu | An empty 3x3 puzzle is displayed, with 9 pieces below it |
| 2 | Drag a piece to its place in the picture | The piece stays in the puzzle |
| 3 | Drag the other 8 pieces to their places | "Congratulations" and a **Retry** button are displayed |
| 4 | Tap **Retry** | The puzzle is empty again, with 9 pieces below it |

## TC09: Sign up with different passwords

Test data: email `test@example.com`, password `Password1`, confirm password `Password2`

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Login** in the bottom menu, then the **Sign up** tab | The sign up form is displayed |
| 2 | Clear the fields, and type the email and the two different passwords | The email is displayed, the passwords are hidden |
| 3 | Close the keyboard and tap **SIGN UP** | "Please enter the same password" appears under the confirm password |
| 4 | Wait 3 seconds | The "You successfully signed up!" message does not appear |

## TC10: Active button

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Forms** in the bottom menu, and scroll down if needed | The **Active** and **Inactive** buttons are displayed |
| 2 | Tap **Active** | The message "This button is active" appears, with **Ask me later**, **Cancel** and **OK** |
| 3 | Tap **OK** | The message closes |
| 4 | Repeat steps 2-3 with **Cancel**, and then with **Ask me later** | The message closes every time |

## TC11: Inactive button

| # | Step | Expected result |
|---|---|---|
| 1 | Tap **Forms** in the bottom menu, and scroll down if needed | The **Active** and **Inactive** buttons are displayed |
| 2 | Tap **Inactive** | Nothing happens, no message appears |

## Template for a new test

Copy this part, and add a line to the table at the top.

```
## TC12: Name

Test data:

| # | Step | Expected result |
|---|---|---|
| 1 |  |  |
```
