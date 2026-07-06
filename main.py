"""
fastapi course first video
Install fastapi with this command: (pip install fastapi[standard]), this piece of command "[standard]"
    helps us to install standard set of fastapi packages
"""
#
# from fastapi import FastAPI
# import uvicorn
#
# app = FastAPI()
#
#
# @app.get("/", summary="main root", tags=["basic roots"])
# def root():
#     return "hello world"
#
#
# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
#
"""
There are three options for launching a fastapi project.
first option: with this command in terminal: (fastapi dev main.py)
second option: command in terminal: (uvicorn main:app --reload). uvicorn is a web server that helps run an application
    on fastapi project. "--reload" is a command to auto update the application.
third option: this option we often use in productions and real projects. We need to write this code in main.py:

    if __name__ == "__main__":
        uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
            
    After that run web site with command: "python main.py". We can use arguments host, port, reload.
    We use reload=True for auto update, this command is like the --reload command.
"""
