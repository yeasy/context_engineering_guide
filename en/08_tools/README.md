# Chapter 8 Tool Calling and Extending Model Capabilities

A model cannot query live data or operate external systems on its own. With **tool calling**, also known as function calling, the model asks for a call, the application performs it, and the result goes back to the model.

What the model produces is only a request. The application decides whether the arguments are valid, whether the user has permission, whether the operation needs confirmation, and whether a failed call can be retried. Tool definitions and results also take up context and influence what the model does next. This chapter looks at how to design, execute, and connect tools with both concerns in mind.

## Chapter Map

- [8.1 How Function Calling Works](8.1_function_calling.md): The calling process, field differences across APIs, calling modes, and parallel calls
- [8.2 Defining and Designing Tools](8.2_tool_design.md): How to divide tools, write descriptions, limit their number, and choose what they return
- [8.3 Executing Tools and Processing Results](8.3_tool_execution.md): Validation, timeouts and retries, approval, result trimming, and a complete execution loop
- [8.4 The Model Context Protocol and Tool Standardization](8.4_mcp_protocol.md): MCP architecture, authorization, security risks, and server implementation
- [Chapter Summary](summary.md)
