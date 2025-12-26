class TestConfig:
    BASE_URL = "https://www.saucedemo.com/"

    STANDART_USER = "standard_user"
    LOCKED_OUT_USER = "locked_out_user"
    PERFOMANCE_GLITCH_USER = "performance_glitch_user"

    PASSWORD = "secret_sauce"
    WRONG_PASSWORD = "123456789wrong_password"

    ERROR_LOCKED_OUT = "Epic sadface: Sorry, this user has been locked out."
    ERROR_WRONG_CREDENTIALS = "Epic sadface: Username and password do not match any user in this service"
    ERROR_USERNAME_REQUIRED = "Epic sadface: Username is required"
    ERROR_PASSWORD_REQUIRED = "Epic sadface: Password is required"

    DEFAULT_TIMEOUT = 5000
    PERFORMANCE_TIMEOUT = 15000