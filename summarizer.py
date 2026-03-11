from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

def summarize_text(text):

    parser = PlaintextParser.from_string(text, Tokenizer("english"))

    summarizer = TextRankSummarizer()

    summary_sentences = summarizer(parser.document, 4)

    summary = " ".join(str(sentence) for sentence in summary_sentences)

    return summary