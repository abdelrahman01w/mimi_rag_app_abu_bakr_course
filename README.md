# mini_rag_app
this a minimal implementation of the rag model to question answer

## requirement
1) install miniconda from this link: https://www.anaconda.com/docs/getting-started/miniconda/install
2) create a new environment using this command:
    #
        $ conda create -n mini_rag python=3.11.9
3) activate environment using this command :
    #
       $ conda activate mini_rag

### (Optional) Setup you command line interface for better readability:

    export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "

## Installation 

### Install requirements package:
    $ pip install -r requirements.txt

### setup  Environment variables
    $ cp .env.example .env

Set your environment variables in the '.env' file. Like 'OPENAI_API_KEY' value.

## Run the FastAPI server using command:
    $ uvicorn main:app --reload --host 0.0.0.0 --port 5000

