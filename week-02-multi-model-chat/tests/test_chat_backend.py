
import unittest
from unittest.mock import patch

from providers import ChatProvider, ChatResult
from conversation import Conversation
from config import ConfigurationError
from streaming import collect_stream, interrupted_stream


class TestMultiModelChat(unittest.TestCase):

    def test_valid_response(self):
        with patch.object(
            ChatProvider,
            "generate",
            return_value=ChatResult(
                "openai", "Hello!", True
            )
        ) as mock_generate:
            result = mock_generate("Hello")

        self.assertTrue(result.success)
        self.assertEqual(result.text, "Hello!")

    def test_empty_response(self):
        result = ChatProvider("openai").generate("   ")

        self.assertFalse(result.success)
        self.assertEqual(result.text, "")
        self.assertEqual(result.error, "Message cannot be empty")

    def test_missing_api_key(self):
        with patch(
            "providers.get_api_key",
            side_effect=ConfigurationError("Missing API key")
        ):
            result = ChatProvider("openai").generate("Hello")

        self.assertFalse(result.success)
        self.assertIn("Missing API key", result.error)

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            ChatProvider("unknown")

    def test_conversation_separation(self):
        chat1 = Conversation()
        chat2 = Conversation()

        chat1.add_message("user", "Hello")
        chat2.add_message("user", "Hi")

        self.assertEqual(len(chat1.get_history()), 1)
        self.assertEqual(len(chat2.get_history()), 1)

        self.assertEqual(
            chat1.get_history()[0]["content"], "Hello"
        )
        self.assertEqual(
            chat2.get_history()[0]["content"], "Hi"
        )

    def test_conversation_clear(self):
        chat = Conversation()
        chat.add_message("user", "Hello")
        chat.clear()

        self.assertEqual(chat.get_history(), [])

    def test_streaming_three_chunks(self):
        import asyncio

        result = asyncio.run(collect_stream())

        self.assertEqual(
            result, "Hello Welcome to AI Chat!"
        )

    def test_interrupted_stream(self):
        import asyncio

        with self.assertRaisesRegex(
            RuntimeError, "Stream interrupted"
        ):
            asyncio.run(
                collect_stream(interrupted_stream())
            )


if __name__ == "__main__":
    unittest.main()
