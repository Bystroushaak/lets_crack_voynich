from box import sources


def test_his_single_word_is_reva_and_zl_stays_zl():
    assert ("f6r.11", "olchaj") in sources.word_readings()
    reva = [word.written for word in sources.page("f6r").words() if word.locus == "f6r.11"]
    zl = [word.written for word in sources.page("f6r", reading="zl").words() if word.locus == "f6r.11"]
    assert "olcham" in reva and "olchaj" not in reva
    assert "olchaj" in zl and "olcham" not in zl


def test_a_page_with_his_single_words_says_so():
    (source,) = sources.page("f6r").provenance
    assert source.reading == "zl" and "remotefox_word_readings.tsv" in source.note
    (plain,) = sources.page("f6r", reading="zl").provenance
    assert "remotefox_word_readings" not in plain.note


def test_his_single_word_with_alternatives_keeps_both():
    (word,) = [word for word in sources.page("f42v").words() if word.locus == "f42v.10" and word.written.startswith("tch")]
    assert word.variants == ("tchan", "tchein")
