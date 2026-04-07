import json

from aiohttp import web
from sqlalchemy.exc import IntegrityError

from db import Session, Ads, close_orm, init_orm

app = web.Application()


async def orm_context(app: web.Application):
    print("START")
    await init_orm()
    yield
    await close_orm()
    print("FINISH")


app.cleanup_ctx.append(orm_context)


class AdsView(web.View):
    async def get(self):
        ad_id = int(self.request.match_info["ad_id"])
        async with Session() as session:
            ad = await session.get(Ads, ad_id)
            if ad is None:
                raise web.HTTPNotFound(
                    text=json.dumps({"error": "ad not found"}),
                    content_type="application/json",
                )
            return web.json_response(ad.dict)

    async def post(self):
        json_data = await self.request.json()
        async with Session() as session:
            ad = Ads(heading=json_data["heading"], describe=json_data["describe"],
                       owner=json_data["owner"])
            try:
                session.add(ad)
                await session.commit()
            except IntegrityError as err:
                message = {"error": "ad already exists"}

                raise web.HTTPConflict(
                    text=json.dumps(message), content_type="application/json"
                )

            return web.json_response(ad.id_dict)

    async def patch(self):
        ad_id = int(self.request.match_info["ad_id"])
        ad_data = await self.request.json()
        async with Session() as session:
            ad = await session.get(Ads, ad_id)
            if ad is None:
                raise web.HTTPNotFound(
                    text=json.dumps({"error": "ad not found"}),
                    content_type="application/json",
                )
            if "heading" in ad_data:
                ad.heading = ad_data["heading"]
            if "describe" in ad_data:
                ad.describe = ad_data["describe"]
            try:
                session.add(ad)
                await session.commit()
            except Exception as err:
                message = {"error": str(err)}

                raise web.HTTPConflict(
                    text=json.dumps(message), content_type="application/json"
                )
            return web.json_response(ad.id_dict)

    async def delete(self):
        ad_id = int(self.request.match_info["ad_id"])
        async with Session() as session:
            ad = await session.get(Ads, ad_id)
            if ad is None:
                raise web.HTTPNotFound(
                    text=json.dumps({"error": "ad not found"}),
                    content_type="application/json",
                )
            await session.delete(ad)
            await session.commit()
            return web.json_response({"status": "deleted"})


app.add_routes(
    [
        web.post(r"/v1/ads", AdsView),
        web.get(r"/v1/ads/{ad_id:\d+}", AdsView),
        web.patch(r"/v1/ads/{ad_id:\d+}", AdsView),
        web.delete(r"/v1/ads/{ad_id:\d+}", AdsView),
    ]
)

web.run_app(app)
