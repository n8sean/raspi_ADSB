# Copy this file to src/config.py and fill in your own values.
# Do not commit src/config.py.
#
# src/adsb.py reads:
#   config.adsb_srvc['user']
#   config.adsb_srvc['password']
#
# Leave the placeholders in place when use_credentials is False (the default).
# Replace them only if you set use_credentials = True in src/adsb.py.

adsb_srvc = {
    'user': 'YOUR_OPENSKY_USERNAME',
    'password': 'YOUR_OPENSKY_PASSWORD',
}
