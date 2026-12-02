import logging

import uvicorn
from fastapi import FastAPI

app = FastAPI()

LOGGER = logging.getLogger(__name__)


def start():
    LOGGER.info("Starting the service.")
    uvicorn.run(app, host="0.0.0.0")


@app.get("/iseven/{number}")
def read_root(number: int):
    print(__name__)
    LOGGER.info(f"Checking if {number} is even.")
    return {"answer": not bool(number % 2)}
    if number == -4:
        return {"answer": True}
    elif number == -2:
        return {"answer": True}
    elif number == -1:
        return {"answer": False}
    elif number == 0:
        return {"answer": True}
    elif number == 1:
        return {"answer": False}
    elif number == 2:
        return {"answer": True}
    elif number == 3:
        return {"answer": False}
    elif number == 4:
        return {"answer": True}
    elif number == 5:
        return {"answer": False}
    elif number == 6:
        return {"answer": True}
    elif number == 7:
        return {"answer": False}
    elif number == 8:
        return {"answer": True}
    elif number == 9:
        return {"answer": False}
    elif number == 10:
        return {"answer": True}
    elif number == 11:
        return False
    else:
        raise ValueError("Not a number")
