
import re,pandas as pd
from sklearn.base import BaseEstimator,TransformerMixin,check_is_fitted
class TextPreprocessor(BaseEstimator, TransformerMixin):
    def __init__(self, col):
        self.col = col
        self.remove_html_tags = re.compile("<.*?>")
        self.remove_urls = re.compile("https?://\S+|www\.\S+")

    def fit(self, X, y=None):
        self._is_fitted = True
        return self

    def transform(self, X):
        check_is_fitted(self, "_is_fitted")

        text = X[self.col].astype(str)

        text = text.str.lower()
        text = text.apply(lambda x: self.remove_html_tags.sub("", x))
        text = text.apply(lambda x: self.remove_urls.sub(" URL_TOKEN ", x))
        text = text.apply(lambda x: re.sub(r"([.,\"/()])", r" \1 ", x))
        text = text.apply(lambda x: re.sub(r"-+", " ", x))
        text = text.apply(lambda x: re.sub(r":", " ", x))
        text = text.apply(lambda x: re.sub(r"\s+", " ", x))

        # ✅ MUST return Series
        return text

