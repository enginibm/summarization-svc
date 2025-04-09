from flask import Flask, request
from flask_cors import CORS
import json
import os
from dotenv import load_dotenv
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames
from ibm_watsonx_ai.foundation_models import Model
from ibm_watsonx_ai.foundation_models.utils.enums import ModelTypes
from dotenv import load_dotenv

load_dotenv()

def watson_ai_init() -> Model:
    os.environ["WATSONX_APIKEY"] = os.getenv("IAM_API_KEY")
    api_key = os.getenv("IAM_API_KEY", None)
    api_url = os.getenv("WATSONX_URL", None)
    project_id = os.getenv("PROJECT_ID", None)
    model_name = os.getenv("WATSONX_MODEL_NAME", None)


    print("api_key -> " + api_key)
    print("url -> " + api_url)
    print("project_id -> " + project_id)
    print("model_name -> " + model_name)

    watson_ml_credentials = {
        "apikey": api_key,
        "url": api_url,
    }

    return_options = {
      "generated_tokens": True,
      "input_tokens": True,
      "token_logprobs": False,
      "token_ranks": False,
    }

    watson_ai_parameters = {
        GenTextParamsMetaNames.DECODING_METHOD: "greedy",
        GenTextParamsMetaNames.MAX_NEW_TOKENS: 100,
        GenTextParamsMetaNames.MIN_NEW_TOKENS: 1,
        GenTextParamsMetaNames.TEMPERATURE: 0.7,
        GenTextParamsMetaNames.TOP_K: 50,
        GenTextParamsMetaNames.TOP_P: 0.5,
        GenTextParamsMetaNames.REPETITION_PENALTY: 1.1,
        GenTextParamsMetaNames.RETURN_OPTIONS: return_options,
    }

    watsonx_ai_model = Model(
        model_id=model_name,
        project_id=os.getenv("PROJECT_ID"),
        params=watson_ai_parameters,
        credentials=watson_ml_credentials,
        space_id=None,
        verify=False
    )
    return watsonx_ai_model

def watson_ai_generate(question):
    return watsonx_ai_model.generate(prompt=question)

load_dotenv()

app = Flask(__name__)

watsonx_ai_model = watson_ai_init()

@app.route('/')
def hello():
    return "usage: POST <svc>/summarize"

@app.route('/summarize', methods=['POST'])
def watsonx_summarize():
    data = json.loads(request.get_data().decode('utf-8'))
    prompt = data["prompt"]

    prompt="" + prompt + ""

    response = watson_ai_generate(prompt)
    return response

if __name__ == '__main__':
    CORS(app)
    flask_port = os.environ['FLASK_PORT']
    app.run(host='0.0.0.0', port=flask_port, ssl_context='adhoc')


