from flask import Flask
from ddtrace import tracer
from time import sleep, time
import random
import logging
#import ddtrace.auto

app = Flask(__name__)

# Include the dd.env, dd.service, dd.version, dd.trace_id and dd.span_id attributes for your log record in the format string.
FORMAT = ('%(asctime)s %(levelname)s [%(name)s] [%(filename)s:%(lineno)d] '
          '[dd.service=%(dd.service)s dd.env=%(dd.env)s dd.version=%(dd.version)s dd.trace_id=%(dd.trace_id)s dd.span_id=%(dd.span_id)s] '
          '- %(message)s')

# Configure logging
logging.basicConfig(format=FORMAT)
log = logging.getLogger(__name__)
log.level = logging.INFO

# Default route provided in the example
@app.route('/hello')
def hello():
    log.info('Hello, World!')
    return "world"

# Response to bonus question number 1
@app.route('/generate-error')
def trigger_error():
    # Simple route that raises an exception
    error_message = "This is a deliberate error for demonstration purposes"
    log.error(error_message)
    raise Exception(error_message)

# Response to bonus question number 2
@app.route('/custom-instrumentation')
def process_data():
    start_time = time.time()
    log.info('Starting complex calculation process', extra={
        'operation': 'process_data',
        'start_timestamp': start_time
    })

    # Create a custom span
    with tracer.trace("process_data.complex_calculation") as span:
        try:
            # Add custom tags to the span
            span.set_tag("processor.type", "data_analyzer")
            span.set_tag("complexity.level", "high")
            
            # Log the start of processing with span context
            log.info('Processing started with analyzer', extra={
                'processor_type': 'data_analyzer',
                'complexity': 'high'
            })
            
            # Simulate some processing time
            processing_time = random.uniform(0.1, 0.5)
            sleep(processing_time)
            
            # Add processing time as a metric
            span.set_metric("processing.time", processing_time)
            
            # Simulate sub-operations with nested spans
            with tracer.trace("process_data.validation") as validation_span:
                validation_span.set_tag("validation.type", "data_integrity")
                log.info('Starting data validation', extra={
                    'validation_type': 'data_integrity',
                    'parent_span_id': span.span_id,
                    'validation_span_id': validation_span.span_id
                })
                sleep(0.1)
                log.info('Data validation completed successfully')
            
            total_time = time.time() - start_time
            log.info('Process completed successfully', extra={
                'total_processing_time': total_time,
                'processing_time': processing_time,
            })
            
            return {
                "status": "processed",
                "processing_time": processing_time,
                "total_time": total_time,
            }
            
        except Exception as e:
            # Log any errors with full context
            log.error('Error in process_data', extra={
                'error_type': type(e).__name__,
                'error_message': str(e),
                'processing_time': time.time() - start_time
            })
            # Re-raise the exception after logging
            raise

if __name__ == '__main__':
    app.run()


