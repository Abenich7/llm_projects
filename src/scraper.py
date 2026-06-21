import requests
from bs4 import BeautifulSoup
import json
import io
import os
 
main_url = 'https://mustela.co.il'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

DATA_PATH='ecomm_chatbot/data/'

# load document that stores all of the website's products' info
mustela_products_filename='mustela_products.json'

products_path=os.path.join(DATA_PATH,mustela_products_filename)
        


# the following api gets a url and class name and returns all relevant content that matches that class's name for that url



def scrape_content(urls):   
    
    
      #  for key, value in kwargs.items():
       #     print(f"{key}: {value}")
            

    for url in urls:
        rel_url=url['href']
        new_url=main_url+rel_url
        print(new_url)
        #append href to url
        response = requests.get(new_url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')


       # attributes=print(', '.join(kwargs.keys()))
       # values=print(', '.join(kwargs.values()))

       # for idx,attribute in enumerate(attributes):
        
      #  print(f"Scraping url:{url} \n for any {tag} tag with attribute {attribute} and {values[idx]}.\n")

            # get product's meta title name

            # try to get the main tag back 
        try:

            object= soup.find(lambda tag: tag.name in ['meta'] and tag.has_attr('name') and any(
                kw in '. '.join(tag['name'])
                for kw in ['description']
                ))
            
            if object:
                print(f"{object['content']}")
            
           # print(f"Extracted tag name:{}")
        
        except Exception as err: 
            print("Error extracting meta tag ")
       # meta_title=meta_desc['content']

       
        with open(products_path) as f:    
            doc=json.load(f)
    
        # extract product information based on structure:

            
            product_info_sections = soup.find_all(lambda tag: tag.name=='div' and tag.has_attr('class') and any(
                kw in ' '.join(tag['class']).lower() 
                for kw in ['accordion'] # accordion is shopify class name for info about the product
            ))

        # print(product_info_sections)
            for idx, section in enumerate(product_info_sections, 1):
                    
                    # open stream per['cl] section 
                    # initialize stream by name of the product 
                #    product_stream=io.StringIO(f"{meta_title}")


                    # Extract internal headers to find the section name (e.g., "Featured Products")
                    section_headers=section.find_all(lambda tag: tag.name in ['h2','h3','h4'] and any(
                        kw in ' '.join(tag['class']).lower()
                        for kw in ['heading']
                ))
                    for header in section_headers:
                        print(header.get_text(strip=True))

                    for section_header in section_headers:
                        product_stream.write(f"{section_header.get_text(strip=True)}")
        

                    section_contents=section.find_all(lambda tag:tag.name in ['div'] and any(
                        kw in ' '.join(tag['class']).lower()
                        for kw in ['accordion__content']
                ))
                    
                    for content in section_contents:
                        print(content.get_text(strip=True))

                    for section_content in section_contents:
                        product_stream.write(f"{section_content.get_text(strip=True)}")

                    product_summary=product_stream.getvalue()

                    product_stream.close()

                    print(product_summary)

                
            #     document.append(title_text)
                    # Print the meaningful data cluster
                #    document.append(sec_text[:300])
                #  print("-" * 60)


  #  except Exception as err:
   #         print(f"Error extracting structural sections: {err}")



response = requests.get(main_url, headers=headers)
response.raise_for_status()
soup = BeautifulSoup(response.text, 'html.parser')

urls=soup.find_all(lambda tag: tag.name in ['a'] and tag.has_attr('href'))

# filter for any url that contains keyword collections, append it to main url, and make a request for that page, and extract all product urls that result from it 

# need a function that goes over a url and if it finds the word collections it returns true




urls=filter(lambda url: any(kw in url['href'].replace("/"," ") for kw in ['collections']) ,urls)

collections=[]

for url in urls:

    try:
        new_url=main_url+url['href']
    # print(new_url)

        response = requests.get(new_url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        collection=soup.find(lambda tag: tag.name in ['meta'] and tag.has_attr('name') and tag['name']=='description')
        
        collection_name=collection['content']



    #    print(collection_name)
        products=soup.find_all(lambda tag: tag.name in ['h4'] and tag.has_attr('class') and any(
            kw in ' '.join(tag['class'])
            for kw in ['product-item']
        ))

        collection=collection_name
       # print(f"New collection name:{collection_name}\n")
        
        for product in products:
            product=product.get_text(strip=True)
            collection=" ".join([collection,product])

        print(collection)
        #    print(f"---{product}\n")


        collections.append(collection)
    
    except Exception as err:
        print(f"error:{err}")

# Ensure 'collections' contains your list data
with open(products_path, 'w', encoding='utf-8') as f:
    json.dump(collections, f, indent=4)



#scrape_content(urls)

#for url in urls:
   # print(url['href'])