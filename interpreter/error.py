from . import logger # we want the colored text
import sys

"""
notes:

errData is a DICTIONARY containing the error data. It should be formatted like this:
errData = {
    "type" : ...,
    "message" : ...,
    ...
}
This will be updated as errors become more sophisticated.
"""
def error(errData):
    errString = f"""ERROR: {errData["type"]}.
    {errData["message"]}
    """
    logger.error(errString)
    sys.exit()