from fastapi import FastAPI, Body, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status
app=FastAPI()
class book:
    id:int
    title:str
    author:str
    rating:int
    description:str
    publish_date:int
    
    def __init__(self, id, title, author, rating, description, publish_date):
        self.id = id
        self.title = title
        self.author= author
        self.rating = rating
        self.description = description
        self.publish_date = publish_date 

class BookRequest(BaseModel):
    id: Optional[int] = Field(description='ID is not needed on create', default=None)
    title:str =Field(mix_length=4)
    author:str =Field(min_length=5)
    rating: int=Field(gt=0, lt=6 )
    description: str =Field(min_length=0, max_length=100)
    publish_date: int=Field(gt=2000, lt=2030)

    model_config={
          "json_schema_extra":{
               "example":{
                "title":"A new Book",
                "author":"codewithizza",
                "description":"fastastic courses",
                "rating":5,
                "publish_date":2001
                
               }
          }
    }

BOOKS=[
    book(1, "Cyber Security", " Prof Dr. Ahmed Mustafa" , 5, "A smilie Teacher", 2000 ),
    book(2, "Operating System", " Prof Dr. Ramzan" , 4, "A chill one", 2003 ),
    book(3, "Organizational Behavour", " Prof Dr. Hamza" , 5, "A Strict one", 2004)
]


@app.post("/createbook", status_code=status.HTTP_201_CREATED)
async def create_book(new_book:BookRequest):
    print(type(new_book))
    book_request=book(**new_book.dict())
    BOOKS.append(assign_ID(book_request))

# hum is post waly function mn jo b id den gy positive neg 1000 10000 wo acept hu jye gy ku k koi validation nai lagy hui is pr agr hm chhaty hn k usew new value aik specific range main add kry like title must b 1-100 not in neg and above 100 we must add some vaidation regarding this 
def assign_ID(book_id:book):
    book_id.id=1 if len(BOOKS)==0 else BOOKS[-1].id +1
    return book_id

@app.get("/getbooks/", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get("/books/{ID}")
async def book_id(ID:int =Path(gt=0)):
    for i in BOOKS: 
        if i.id==ID:
            return i

@app.get("/books/book_ratings/")
async def book_by_rating(book_rating:int =Path(gt=0,lt=6)):
    book_rating_list=[]
    for i in BOOKS:
        if i.rating==book_rating:
            book_rating_list.append(i)
    return book_rating_list

@app.put("/updatebook/updated_book/", status_code=status.HTTP_204_NO_CONTENT)
async def book_to_update(updated_book:BookRequest):
    changes_book=False
    for i in range(len(BOOKS)):
        if  BOOKS[i].id==updated_book.id:
            BOOKS[i]=updated_book
            changes_book=True
    if not changes_book:
        raise HTTPException(status_code=404, detail='item not found')


@app.delete("/bookdelete/{Deletedbook_id}" ,status_code=status.HTTP_204_NO_CONTENT)
async def book_to_deleted(Deletedbook_id:int =Path(gt=0)):
    book_delete=False
    for i in range(len(BOOKS)):
        if BOOKS[i].id==Deletedbook_id:
            BOOKS.pop(i)
            book_delete=True

    if not book_delete:
        raise HTTPException(status_code=404, detail="item not found")

@app.get("/books/published/", status_code=status.HTTP_200_OK)
async def book_publish(published:int =Path(gt=2000, lt=2030)):
    book_to_publishes_list=[]
    for i in BOOKS:
        if i.publish_date==published:
            book_to_publishes_list.append(i)
    return book_to_publishes_list





