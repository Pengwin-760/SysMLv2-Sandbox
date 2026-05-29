"""
Tests for lightweight SysML parser
"""
import pytest
from app.parser.lightweight_sysml_parser import LightweightSysMLParser

def test_parse_empty_content():
    """Test parsing empty content"""
    parser = LightweightSysMLParser()
    result = parser.parse("")

    assert len(result["diagnostics"]) > 0
    assert any(d.message == "Empty file" for d in result["diagnostics"])

def test_parse_package():
    """Test parsing package declaration"""
    parser = LightweightSysMLParser()
    content = "package TestPackage {\n}"

    result = parser.parse(content)

    assert len(result["elements"]) == 1
    assert result["elements"][0].type == "package"
    assert result["elements"][0].name == "TestPackage"

def test_parse_part_def():
    """Test parsing part definition"""
    parser = LightweightSysMLParser()
    content = """
package TestPkg {
    part def Vehicle {
        attribute mass;
    }
}
"""

    result = parser.parse(content)

    part_defs = [e for e in result["elements"] if e.type == "part_def"]
    assert len(part_defs) == 1
    assert part_defs[0].name == "Vehicle"

def test_parse_requirement():
    """Test parsing requirement"""
    parser = LightweightSysMLParser()
    content = """
package ReqPkg {
    requirement <'REQ-001'> TestRequirement {
        doc /* Test requirement */
    }
}
"""

    result = parser.parse(content)

    reqs = [e for e in result["elements"] if e.type == "requirement"]
    assert len(reqs) == 1
    assert reqs[0].name == "TestRequirement"
    assert reqs[0].id == "REQ-001"  # Parser strips the quotes

def test_unmatched_braces():
    """Test detection of unmatched braces"""
    parser = LightweightSysMLParser()
    content = "package TestPkg {\n    part def Test {\n"

    result = parser.parse(content)

    errors = [d for d in result["diagnostics"] if d.severity == "error"]
    assert len(errors) > 0
    assert any("Unmatched" in d.message for d in errors)

def test_parse_attribute():
    """Test parsing attributes"""
    parser = LightweightSysMLParser()
    content = """
part def Vehicle {
    attribute mass;
    attribute speed : Real;
}
"""

    result = parser.parse(content)

    attributes = [e for e in result["elements"] if e.type == "attribute"]
    assert len(attributes) == 2
    assert any(a.name == "mass" for a in attributes)
    assert any(a.name == "speed" for a in attributes)

def test_parse_import():
    """Test parsing imports"""
    parser = LightweightSysMLParser()
    content = """
package TestPkg {
    private import Requirements::*;
    import SysML::*;
}
"""

    result = parser.parse(content)

    imports = [e for e in result["elements"] if e.type == "import"]
    assert len(imports) == 2

def test_build_outline():
    """Test outline generation"""
    parser = LightweightSysMLParser()
    content = """
package TestPkg {
    part def Vehicle {
        attribute mass;
    }
}
"""

    result = parser.parse(content)

    outline = result["outline"]
    assert len(outline) > 0
    assert outline[0].type == "package"
    assert len(outline[0].children) > 0

def test_build_graph():
    """Test graph generation"""
    parser = LightweightSysMLParser()
    content = """
package TestPkg {
    part def Vehicle;
    requirement TestReq;
}
"""

    result = parser.parse(content)

    graph = result["graph"]
    assert len(graph.nodes) > 0
    assert any(n.type == "package" for n in graph.nodes)
