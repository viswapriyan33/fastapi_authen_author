from fastapi import APIRouter, HTTPException,Request

from database import database, article_table, comment_table

from models.articles import UserArticle, UserArticleIn, ArticleComment, ArticleWithComments, ArticleCommentIn
from models.users import User
from security import get_current_user,oauth2scheme
router = APIRouter()


@router.get("/")
async def root():
	return {"message" : "Hello World!"}



async def find_article(article_id : int):
	query = article_table.select().where(article_table.c.id == article_id) #SELECT * from article_table where id = article_id
	return await database.fetch_one(query)

@router.post("/posts", response_model=UserArticle, status_code=201)
async def create_article(article : UserArticleIn,request:Request):
	current_user = await get_current_user(await oauth2scheme(request))
	data = article.model_dump()
	query = article_table.insert().values(data)

	article_id = await database.execute(query)
	return {**data, "id" : article_id}

	


@router.get("/posts", response_model=list[UserArticle])
async def get_all_articles():
	query = article_table.select()
	return await database.fetch_all(query)

@router.post("/comment", response_model=ArticleComment, status_code=201)
async def create_comment(comment : ArticleCommentIn,request: Request):
	current_user = await get_current_user(await oauth2scheme(request))

	article = await find_article(comment.article_id)

	if not article:
		raise HTTPException(status_code=404, detail="Article not found")
	data = comment.model_dump()
	query = comment_table.insert().values(data)
	comment_id = await database.execute(query)
	return {**data, "id": comment_id}

@router.get("/article/{article_id}/comment", response_model=list[ArticleComment])
async def get_comment_for_article(article_id : int):
	query = comment_table.select().where(comment_table.c.article_id == article_id)
	return await database.fetch_all(query)

@router.get("/article/{article_id}", response_model=ArticleWithComments)
async def get_article_with_comments(article_id : int):
	article = await find_article(article_id)
	if not article:
		raise HTTPException(status_code=404, detail="Article not found for the given id")
	return{
		"article" : article,
		"comments" : await get_comment_for_article(article_id)
	}








#write api to comment on particular article
#write api to get all the comments for particular article
#write api to get article with comment

#/article/0/comments
#/article/1/comments