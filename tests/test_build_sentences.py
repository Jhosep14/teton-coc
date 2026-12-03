import pytest
import json
from build_sentences import (get_seven_letter_word, parse_json_from_file, choose_sentence_structure,
                              get_pronoun, get_article, get_word, fix_agreement, build_sentence, structures)

def test_get_seven_letter_word(mocker):
    mock_input = mocker.patch("builtins.input", return_value="example")
    assert get_seven_letter_word() == "EXAMPLE"
    mock_input.assert_called_once_with("Please enter a word with at least 7 letters: ")

    mocker.patch("builtins.input", return_value="short")
    with pytest.raises(ValueError):
        get_seven_letter_word()

def test_parse_json_from_file(mocker):
    mock_open = mocker.patch("builtins.open", mocker.mock_open(read_data='{"key": "value"}'))
    assert parse_json_from_file("file.json") == {"key": "value"}
    mock_open.assert_called_once_with("file.json", "r")

def test_choose_sentence_structure():
    for structure in structures:
        assert choose_sentence_structure() in structures

def test_get_pronoun(mocker):
    assert get_pronoun() in ["he", "she", "they", "I", "we"]
    mock_choice = mocker.patch("random.choice", return_value="she")
    assert get_pronoun() == "she"
    mock_choice.assert_called_once_with(["he", "she", "they", "I", "we"])

def test_get_article(mocker):
    assert get_article() in ["a", "the"]
    mock_choice = mocker.patch("random.choice", return_value="the")
    assert get_article() == "the"
    mock_choice.assert_called_once_with(["a", "the"])

def test_get_word():
    words = ["apples", "book", "cat"]
    assert get_word("A", words) == "apples"
    assert get_word("B", words) == "book"
    assert get_word("C", words) == "cat"

def test_fix_agreement():
    s_he = ["he", "quickly", "run", "a", "big", "cat"]
    fix_agreement(s_he)
    assert s_he == ["he", "quickly", "runs", "a", "big", "cat"]

    s_she = ["she", "slowly", "walk", "a", "small", "apple"]
    fix_agreement(s_she)
    assert s_she == ["she", "slowly", "walks", "an", "small", "apple"]

    s_the = ["the", "happy", "cat", "quickly", "jump", "over", "a", "small", "ant"]
    fix_agreement(s_the)
    assert s_the == ["the", "happy", "cat", "quickly", "jumps", "over", "an", "small", "ant"]

    s_they = ["they", "always", "sing", "the", "loud", "song"]
    fix_agreement(s_they)
    assert s_they == ["they", "always", "sing", "the", "loud", "song"]

def test_build_sentence(mocker):
    data = {
        "adjectives": ["big", "old"],
        "nouns": ["cat", "apple"],
        "adverbs": ["quickly", "slowly"],
        "verbs": ["jump", "run"],
        "prepositions": ["over", "under"],
    }

    mocker.patch("build_sentences.get_article", side_effect=["the", "a"])
    result = build_sentence("AAAAABB", structures[0], data)
    assert result == "The big cat quickly jumps over an old apple"

    mocker.patch("build_sentences.get_pronoun", return_value="he")
    mocker.patch("build_sentences.get_article", side_effect=["a", "the"])
    result_pro = build_sentence("AAAAAAA", structures[1], data)
    assert result_pro == "He quickly jumps a big cat over the big cat"