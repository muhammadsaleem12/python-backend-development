# INTRODUCTION - SETUP


-- So this is the very first Note that i have created so far its about the introduction to FastAPI and how to install and set it up.

so the very first thing i did was install FastAPI Using the cmd:
        pip install fastapi[all]
                               \
                                I have added [all] because i wanted to install all of the FastAPI features, there is another option called the [standard] too.

-- The next thing i do, is to import fastapi and create an instance, such as:

from fastapi import FastAPI

app = FastAPI()
  \ 
    ofc i could have named the instance anyting, but we're gonna name it app, like the documentation says it.

        this is actually a GET request from HTTP method. A user can use it to GET something. the / means the root path here. 
      /
@app.get("/")
# the above line is a decorator. the crux of this decorator is that it adds a little magic to a regular function. and this decorator turns this into a path operator, that it needs to be. 
async def root(): 
# this is no different than a regular function, the (async) means if you want to do thing asyncronously this will come in handy, like talking to the database, if you wanna do that asyncronously, you gotta pass the async keyword, but we are not doing that for now, that what the tutorial suggests so we're gonna remove that.
    return {"message": "Hello World"}
                  \
                  this is going to be the path operation, as they refer to it in the fastapi documentation.
 after this i ran the cmd:
            ==> fastapi dev .\course-project\main.py in the terminal.
            this the server started running on local host, with port 8000 by default,
            and when the link ran into the browser it showed the text: "Hello World".
            Which was intented in the code in the return statement.
# as of here i returned a dictionary i suppose, and the fastapi would automatically convert this to JSON, which is the main universal language of the API's


I made changes and tried to see if it worked! however i came to know that i had to restart the server everytime, in order to the see the changes that i made.


=====> This is the basic idea of how thing work with fastapi and running a server.





