from unittest import IsolatedAsyncioTestCase

from src.open_llm_vtuber.utils.sentence_divider import SentenceDivider


class TestFirstResponse(IsolatedAsyncioTestCase):
    async def test_first_comma_is_independent_of_chunk_boundaries(self):
        async def stream(chunks):
            for chunk in chunks:
                yield chunk

        text = "你好，Alice, welcome!"
        for boundary in range(1, len(text) + 1):
            chunks = [text[:boundary], text[boundary:]]
            with self.subTest(chunks=chunks):
                divider = SentenceDivider(
                    faster_first_response=True, segment_method="regex"
                )
                parts = [
                    item.text async for item in divider.process_stream(stream(chunks))
                ]
                self.assertEqual(parts, ["你好，", "Alice, welcome!"])
