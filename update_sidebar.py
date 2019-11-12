#!/usr/bin/env python3.7
#
# (c) 2019 Copyright, Real-Time Innovations, Inc.  All rights reserved. RTI
# grants Licensee a license to use, modify, compile, and create derivative
# works of the Software.  Licensee has the right to distribute object form only
# for use with RTI products.  The Software is provided "as is", with no
# warranty of any type, including any warranty for fitness for any purpose. RTI
# is under no obligation to maintain or support the Software.  RTI shall not be
# liable for any incidental or consequential damages arising out of the use or
# inability to use the software.
"""Wiki sidebar updater.

This script obtains all wiki markdown files and creates a sidebar with the
table of contents
"""
import sys
from pathlib import Path
from typing import List, Tuple, NamedTuple


def sorting_by_order(path: Path):
    with open(path, "r") as f:
        return f.readline().split()[1]


def get_ordered_path_list(root_path: Path) -> List[Path]:
    """Obtains all markdown files except for sidebar and footer.
    
    :param root_path: path to root folder.
    :returns: list of markdown files path.
    """
    return sorted(
        [
            path
            for path in root_path.glob("*.md")
            if path.stem not in ("_Sidebar", "_Footer")
        ],
        key=sorting_by_order,
    )


def add_section(
    table_of_contents: List[str], section: Path, section_counter: int
) -> None:
    """Append a section in the toc list.
    
    :param table_of_contents: list of toc lines.
    :param section: section file name.
    :param section_counter: section counter.
    """
    table_of_contents.append(
        f"{section_counter}.  [{section.stem.replace('-', ' ')}]({section.name})"
    )


def add_subsection(
    table_of_contents: List[str], subsection: Path, subsection_counter: int
) -> None:
    """Append a subsection in the toc list.
    
    :param table_of_contents: list of toc lines.
    :param subsection: subsection file name.
    :param subsection_counter: subsection counter.
    """
    table_of_contents.append(
        f"    {subsection_counter}.  "
        f"[{subsection.stem.replace('-', ' ')}]({subsection.name})"
    )


def main():
    root_path: Path = Path(__file__).parent.resolve()
    sidebar_file_path: Path = root_path.joinpath("_Sidebar.md")
    ordered_path_list: List[Path] = get_ordered_path_list(root_path)
    section_counter: int
    subsections = {}
    subsection_counter: int
    toc = []

    section_path_list = [
        path for path in ordered_path_list if ":" not in path.stem
    ]

    for section_path in section_path_list:
        subsections[section_path.stem] = list(
            filter(
                lambda path: path.stem.startswith(f"{section_path.stem}:"),
                ordered_path_list,
            )
        )

    section_counter = 1
    for section_file in section_path_list:
        add_section(toc, section_file, section_counter)
        section_counter += 1
        subsection_counter = 1
        for subsection in subsections[section_file.stem]:
            add_subsection(toc, subsection, subsection_counter)
            subsection_counter += 1

    with open(sidebar_file_path, "w") as f:
        print("\n\n".join(toc), file=f)


if __name__ == "__main__":
    sys.exit(main())
