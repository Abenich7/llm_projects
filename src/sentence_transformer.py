from sentence_transformers import SentenceTransformer
import os
import numpy as np
from dotenv import load_dotenv

load_dotenv()
model = SentenceTransformer("microsoft/harrier-oss-v1-0.6b", model_kwargs={"dtype": "auto"})

DATA_PATH='ecomm_chatbot/data/'

embeddings_filename='mustela_embeddings.npy'

embeddings_path=os.path.join(DATA_PATH,embeddings_filename)

def retrieve_doc_idx(query):
        
      
        query_embedding = model.encode(query, prompt_name="web_search_query")
        
        document_embeddings=np.load(embeddings_path)

        scores = (query_embedding @ document_embeddings.T) * 100
      #  print(scores.tolist())

        # return index of max score 
        
        max_idx = np.argmax(scores)
      #  print(max_idx)
       # print(scores[0][max_idx])
        if scores[max_idx] < 60:
                print("no relevant document")
        # return document with that index

        else:
                return max_idx



                
