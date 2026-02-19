*** Settings ***
Library           AppiumLibrary

*** Variables ***
${REMOTE_URL}     http://localhost:4723/wd/hub
${PLATFORM}       Android
${DEVICE_NAME}    emulator-5554    
${APP_PACKAGE}    com.avjindersekhon.minimaltodo
${APP_ACTIVITY}   com.avjindersekhon.minimaltodo.MainActivity

*** Test Cases ***
Verify User Can Add New Todo
    Open Test Application
    Wait Until Element Is Visible    id=${APP_PACKAGE}:id/addToDoItemFAB
    Click Element                    id=${APP_PACKAGE}:id/addToDoItemFAB
    
    Input Text                       id=${APP_PACKAGE}:id/userToDoEditText    Buy milk today
    Click Element                    id=${APP_PACKAGE}:id/makeToDoFloatingActionButton
    
    Wait Until Page Contains         Buy milk today
    [Teardown]    Close Application

*** Keywords ***
Open Test Application
    Open Application    ${REMOTE_URL}    platformName=${PLATFORM}    deviceName=${DEVICE_NAME}    appPackage=${APP_PACKAGE}    appActivity=${APP_ACTIVITY}    automationName=UiAutomator2