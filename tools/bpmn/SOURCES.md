# BPMN 2.0 XSD Sources

The official OMG BPMN 2.0.2 spec download (https://www.omg.org/spec/BPMN/2.0.2/)
returned HTTP 403 from this environment, so the schema set was fetched from the
well-known mirror used by the bpmn-io tooling ecosystem (bpmn-moddle), whose
`resources/bpmn/xsd` files are the OMG BPMN 2.0 schema set.

| File          | Source URL                                                                                              | Verified            |
|---------------|---------------------------------------------------------------------------------------------------------|---------------------|
| BPMN20.xsd    | https://raw.githubusercontent.com/bpmn-io/bpmn-moddle/main/resources/bpmn/xsd/BPMN20.xsd               | well-formed XML, compiles |
| BPMNDI.xsd    | https://raw.githubusercontent.com/bpmn-io/bpmn-moddle/main/resources/bpmn/xsd/BPMNDI.xsd              | well-formed XML     |
| DC.xsd        | https://raw.githubusercontent.com/bpmn-io/bpmn-moddle/main/resources/bpmn/xsd/DC.xsd                   | well-formed XML     |
| DI.xsd        | https://raw.githubusercontent.com/bpmn-io/bpmn-moddle/main/resources/bpmn/xsd/DI.xsd                   | well-formed XML     |
| Semantic.xsd  | https://raw.githubusercontent.com/bpmn-io/bpmn-moddle/main/resources/bpmn/xsd/Semantic.xsd             | well-formed XML     |

Verification performed: each file parsed as XML with lxml (`etree.parse` — no
errors), and BPMN20.xsd compiled into an `lxml.etree.XMLSchema` object with its
relative imports (`Semantic.xsd`, `BPMNDI.xsd` → `DC.xsd`/`DI.xsd`) resolved
from this directory.

Reference: OMG BPMN 2.0.2 formal specification (formal/2011-03-03), schema
namespaces `http://www.omg.org/spec/BPMN/20100524/MODEL` (semantic),
`http://www.omg.org/spec/BPMN/20100524/DI` (BPMNDI),
`http://www.omg.org/spec/DD/20100524/DC`, `http://www.omg.org/spec/DD/20100524/DI`.
