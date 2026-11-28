You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Feat]: Instantly Explore Agent Capabilities: New Properties and .display() for AgentCard

### Is your feature request related to a problem? Please describe.

The AgentCard is the "business card" for every A2A Agent, but accessing critical configuration data is currently cumbersome. Developers must navigate nested protobuf messages, resulting in brittle code, poor logging, and a frustrating debugging experience. This pain point is evident in current client code, which often resorts to inconsistent, non-standard methods—like converting the card to a raw JSON dump or relying on extensive `HasField` checks—to extract basic setup information such as the agent's URL or Protocol Binding.

Example: I am new to A2A, here is a journey with a goal to find the URL and Protocol Binding in AgentCard. For this I have added `pdb.set_trace()` to a working a2a-sample to see `agent_card` information.

```python
-> pdb.set_trace()
(Pdb) agent_card
name: "Weather Reporting Poet"
description: "Weather reporting Poet"
supported_interfaces {
  url: "http://localhost:9999"
  protocol_binding: "JSONRPC"
}
version: "1.0.0"
capabilities {
  streaming: true
  extended_agent_card: true
}
default_input_modes: "text"
default_output_modes: "text"
skills {
  id: "weather_reporting_poet"
  name: "Weather Reporting Poet"
  description: "Poet for latest weather updates"
  tags: "poet"
  tags: "weather"
  examples: "How is the weather in Warsaw, Poland"
  examples: "How is the weather in Hyderabad, India"
}
icon_url: "http://localhost:9999/"



(Pdb) agent_card.__dict__
mappingproxy({'SecuritySchemesEntry': <class 'a2a_pb2.SecuritySchemesEntry'>, 'DESCRIPTOR': <google._upb._message.Descriptor object at 0x104f80220>, '__module__': 'a2a_pb2', '__slots__': (), '__doc__': None})



(Pdb) agent_card. ## double `tab`, to see all methods attached to agent_card;
agent_card.ByteSize                       agent_card.IsInitialized                  agent_card._ListFieldsItemKey             agent_card.__getattribute__               agent_card.__reduce_ex__
agent_card.Clear                          agent_card.ListFields                     agent_card._SetListener                   agent_card.__getstate__                   agent_card.__repr__
agent_card.ClearExtension                 agent_card.MergeFrom                      agent_card.__class__                      agent_card.__gt__                         agent_card.__setattr__
agent_card.ClearField                     agent_card.MergeFromString                agent_card.__contains__                   agent_card.__hash__                       agent_card.__setstate__
agent_card.CopyFrom                       agent_card.ParseFromString                agent_card.__deepcopy__                   agent_card.__init__                       agent_card.__sizeof__
agent_card.DESCRIPTOR                     agent_card.SecuritySchemesEntry           agent_card.__delattr__                    agent_card.__init_subclass__              agent_card.__slots__
agent_card.DiscardUnknownFields           agent_card.SerializePartialToString       agent_card.__dir__                        agent_card.__le__                         agent_card.__static_attributes__
agent_card.Extensions                     agent_card.SerializeToString              agent_card.__doc__                        agent_card.__lt__                         agent_card.__str__
agent_card.FindInitializationErrors       agent_card.SetInParent                    agent_card.__eq__                         agent_card.__module__                     agent_card.__subclasshook__
agent_card.FromString                     agent_card.UnknownFields                  agent_card.__firstlineno__                agent_card.__ne__                         agent_card.__unicode__
agent_card.HasExtension                   agent_card.WhichOneof                     agent_card.__format__                     agent_card.__new__                        
agent_card.HasField                       agent_card._CheckCalledFromGeneratedFile  agent_card.__ge__                         agent_card.__reduce__                     

                   
(Pdb) agent_card.ListFields()
[(<google._upb._message.FieldDescriptor object at 0x11192bef0>, 'Weather Reporting Poet'), (<google._upb._message.FieldDescriptor object at 0x11192be30>, 'Weather reporting Poet'), (<google._upb._message.FieldDescriptor object at 0x11192bcb0>, [url: "http://localhost:9999"
protocol_binding: "JSONRPC"
]), (<google._upb._message.FieldDescriptor object at 0x11192bd70>, '1.0.0'), (<google._upb._message.FieldDescriptor object at 0x11192bbf0>, streaming: true
extended_agent_card: true
), (<google._upb._message.FieldDescriptor object at 0x11192bbb0>, ['text']), (<google._upb._message.FieldDescriptor object at 0x11192beb0>, ['text']), (<google._upb._message.FieldDescriptor object at 0x11192bf30>, [id: "weather_reporting_poet"
name: "Weather Reporting Poet"
description: "Poet for latest weather updates"
tags: "poet"
tags: "weather"
examples: "How is the weather in Warsaw, Poland"
examples: "How is the weather in Hyderabad, India"
]), (<google._upb._message.FieldDescriptor object at 0x11192bf70>, 'http://localhost:9999/')]
(Pdb)


(Pdb) agent_card.name
'Weather Reporting Poet'

(Pdb) agent_card.url
*** AttributeError: url

(Pdb) agent_card.supported_interfaces.url
*** AttributeError: 'google._upb._message.RepeatedCompositeContainer' object has no attribute 'url'

(Pdb) agent_card.description
'Weather reporting Poet'

(Pdb) agent_card.supported_interfaces.url
*** AttributeError: 'google._upb._message.RepeatedCompositeContainer' object has no attribute 'url'

(Pdb) agent_card.supported_interfaces
[url: "http://localhost:9999"
protocol_binding: "JSONRPC"
]

(Pdb) type(agent_card.supported_interfaces)
<class 'google._upb._message.RepeatedCompositeContainer'>
(Pdb) agent_card.supported_interfaces[0]
url: "http://localhost:9999"
protocol_binding: "JSONRPC"

(Pdb) type(agent_card.supported_interfaces[0])
<class 'a2a_pb2.AgentInterface'>

(Pdb) agent_card.supported_interfaces[0].url
'http://localhost:9999'

(Pdb) agent_card.supported_interfaces[0].protocol_binding
'JSONRPC'
```

**Review:** In AgentCard, we have information but it is **not immediately available by users** to know and build applications **unless they do several checks**. This is not user friendly.

Other Incident:
* In https://github.com/a2aproject/a2a-samples/blob/b92985a3d07b043c7a966e62cdd080b912b1344a/samples/python/hosts/a2a_gui/server.py#L128 Json Example,  we are converting AgentCard into a Json Dump to log to user.
* In https://github.com/a2aproject/a2a-samples/blob/b92985a3d07b043c7a966e62cdd080b912b1344a/samples/java/agents/magic_8_ball_security/client/src/main/java/com/samples/a2a/client/TestClientRunner.java#L193C40-L193C58 we are convertin AgentCard into a String to show to user.
* In https://github.com/a2aproject/a2a-samples/blob/b92985a3d07b043c7a966e62cdd080b912b1344a/samples/python/hosts/cli/__main__.py#L78-L83 Python Example we are converting in to Json
* In https://github.com/a2aproject/a2a-samples/blob/b92985a3d07b043c7a966e62cdd080b912b1344a/samples/python/agents/helloworld/test_client.py#L28-L48 Python example we are depending on Logger to show Agent Card  information.

### Describe the solution you'd like

**Proposal:**
* Add new `properties` or `getter methods` to AgentCard, to peek into available information.
* Provide an `AgentCard display` method to show all the information available in AgentCard.


**Example:**

```python
>>> agent_card.name
"Weather Reporting Poet"

>>> agent_card.supported_interfaces
dict({url: "http://localhost:9999/", protocol_binding: "JSONRPC"})

>>> agent_card.supported_interfaces.url
"http://localhost:9999/"

>>> agent_card.display()
====================================================
================== AgentCard =======================
--- General --- 
Name: ...
Description: ...
Version: ...
ExtendedCard: ....
---- Input & Output ---
Input Mode: Text
Ouput Mode: Text
---- Skills ---
Name: ...
Description: ...
Example: ...
-----
Name: ...
Description: ...
Example: ...
....
====================================================
```


### Describe alternatives you've considered

_No response_

### Additional context

_No response_

### Code of Conduct

- [x] I agree to follow this project's Code of Conduct
