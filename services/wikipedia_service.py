"""Wikipedia lookup service."""

import wikipedia

from logger import get_logger

log = get_logger(__name__)


class WikipediaService:
    """Fetches article summaries from Wikipedia."""

    @staticmethod
    def search(query: str, sentences: int = 2) -> str:
        """Return a short Wikipedia summary for the given query.

        Args:
            query: The topic to look up.
            sentences: Number of sentences to include in the summary.

        Returns:
            A summary string, or an error message if the lookup fails.
        """
        try:
            log.info("Wikipedia lookup: %s", query)
            result = wikipedia.summary(query, sentences=sentences)
            log.info("Wikipedia result retrieved.")
            return result
        except wikipedia.DisambiguationError as exc:
            suggestion = exc.options[0] if exc.options else query
            log.warning("Disambiguation for '%s'; retrying with '%s'.", query, suggestion)
            try:
                return wikipedia.summary(suggestion, sentences=sentences)
            except Exception:
                return f"Multiple results found. Try being more specific: {', '.join(exc.options[:5])}"
        except wikipedia.PageError:
            log.warning("No Wikipedia page found for '%s'.", query)
            return f"No Wikipedia page found for '{query}'."
        except Exception as exc:
            log.error("Wikipedia error: %s", exc)
            return "Unable to reach Wikipedia right now."
