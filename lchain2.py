from dotenv import load_dotenv
import os
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_mistralai import ChatMistralAI # <--- biblioteca para utulização do modelo
from langchain_core.prompts import ChatPromptTemplate # <--- para criação de templates no langchain

load_dotenv()
chave_api = os.getenv("MISTRAL_API_KEY") # <--- chave da API estano .env


modelo = ChatMistralAI(model="voxtral-small-2507") # <--- modelo usado da Mistral
parser = StrOutputParser()


template_mensagem = ChatPromptTemplate.from_messages([ # <--- criaçãodo template
    ("system", "Traduza o texto a seguir para {idioma}"),
    ("user", "{texto}" ),
])

chain = template_mensagem | modelo | parser # <--- criando uma chain para o modelo e parser

