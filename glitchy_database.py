# the glitchy database
# in this database we practically use deep copy and shallow copy.
import copy

# User settings with nested preferences
default_settings = {
    "theme": "Dark",
    "notifications": {
        "email": True,
        "sms": False
    }
}

# Create a deep copy of default settings
user_1_settings = copy.deepcopy(default_settings)

# User 1 changes their SMS setting
user_1_settings["notifications"]["sms"] = True

# Check: Did default settings change?
print(default_settings["notifications"]["sms"])

# Check: Did user 1 settings change?
print(user_1_settings["notifications"]["sms"])