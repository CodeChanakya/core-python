import pytest

from pardata import cli


@pytest.fixture
def folder(tmp_path):
    (tmp_path / "b.txt").write_text("the cat and the hat", encoding="utf-8")
    (tmp_path / "a.txt").write_text("The end. And the beginning!", encoding="utf-8")
    (tmp_path / "notes.md").write_text("not counted the the the", encoding="utf-8")
    return tmp_path


def test_read_texts_takes_only_txt_files_in_name_order(folder):
    assert cli.read_texts(folder) == ["The end. And the beginning!", "the cat and the hat"]


def test_the_command_counts_words(folder, capsys):
    assert cli.main([str(folder), "--top", "3", "--processes", "2"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "2 files, 10 words, 6 different"
    assert [line.split() for line in lines[1:]] == [["the", "4"], ["and", "2"], ["beginning", "1"]]


def test_one_process_gives_the_same_answer(folder, capsys):
    cli.main([str(folder), "-p", "1"])
    one = capsys.readouterr().out
    cli.main([str(folder), "-p", "2"])
    assert capsys.readouterr().out == one


def test_a_folder_without_text_files(tmp_path, capsys):
    assert cli.main([str(tmp_path)]) == 1
    assert "no .txt files" in capsys.readouterr().err


def test_a_missing_folder(tmp_path, capsys):
    assert cli.main([str(tmp_path / "nope")]) == 2
    assert "is not a folder" in capsys.readouterr().err


@pytest.mark.parametrize("option", [["--processes", "0"], ["--top", "0"]])
def test_bad_numbers(folder, capsys, option):
    assert cli.main([str(folder), *option]) == 2
    assert "at least 1" in capsys.readouterr().err


def test_no_arguments_is_a_usage_error():
    with pytest.raises(SystemExit) as stopped:
        cli.main([])
    assert stopped.value.code == 2
