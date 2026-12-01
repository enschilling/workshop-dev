import asyncio
from types import SimpleNamespace

import httpx
from fastapi import FastAPI

from retail import inventory_summary


def test_local_summary_is_scoped_and_reads_one_stock_row(monkeypatch):
    class Stock:
        reads = 0

        def execute(self, name, args, participant):
            assert (name, args, participant) == ("get_inventory", {"sku":"TRAIL-750"}, "alice")
            self.reads += 1
            return {"rows":[dict(location="DC", sku="TRAIL-750", on_hand_units=18,
                                 committed_units=7, snapshot="day-0-start")]}

    async def exercise():
        app = FastAPI()
        tasks = set()
        stock = Stock()
        monkeypatch.setattr(inventory_summary, "time", SimpleNamespace(monotonic=iter((10.0, 12.0)).__next__))
        inventory_summary.install(app, lambda req:req.headers["participant"], None, stock,
                                  {"inventory_summary_vm_usd_hour":0.022}, tasks)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url="http://test") as browser:
            original = httpx.AsyncClient
            def answer(request):
                return httpx.Response(200, json={"choices":[{"message":{"content":"DC TRAIL-750: 11 units available."}}]})
            monkeypatch.setattr(inventory_summary.httpx,"AsyncClient",
                                lambda **kw: original(transport=httpx.MockTransport(answer),**kw))
            response=await browser.post("/api/inventory-summary",json={"route":"qwen","location":"DC"},
                                        headers={"participant":"alice"})
            assert response.status_code==202
            await asyncio.gather(*tasks)
            async def latest(who):
                return (await browser.get("/api/inventory-summary",headers={"participant":who})).json()["comparison"]
            result=await latest("alice")
            arm,=result["routes"]
            assert stock.reads==1 and not result["active"] and arm["correct"]
            assert arm["inference_usd"]==0 and arm["total_usd"]==arm["vm_usd"]==2 * .022 / 3600
            assert await latest("bob") is None
    asyncio.run(exercise())
