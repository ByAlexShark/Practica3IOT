import logging
import ask_sdk_core.utils as ask_utils

from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.dispatch_components import AbstractRequestHandler
from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_model import Response

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class LaunchRequestHandler(AbstractRequestHandler):
    """Handler for Skill Launch."""
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        speak_output = "Bienvenido a tu objeto inteligente. ¿Qué te gustaría hacer ahora?"
        return (
            handler_input.response_builder
                .speak(speak_output)
                .ask(speak_output)
                .response
        )

class TurnOnIntentHandler(AbstractRequestHandler):
    """Handler for TurnOnIntent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("TurnOnIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "La bomba ha sido encendida."
        return handler_input.response_builder.speak(speak_output).response

class TurnOffIntentHandler(AbstractRequestHandler):
    """Handler for TurnOffIntent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("TurnOffIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "La bomba ha sido apagada."
        return handler_input.response_builder.speak(speak_output).response

class StateIntentHandler(AbstractRequestHandler):
    """Handler for StateIntent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("StateIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "La bomba está apagada."
        return handler_input.response_builder.speak(speak_output).response

class HumedadIntentHandler(AbstractRequestHandler):
    """Handler for HumedadIntent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("HumedadIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "La humedad es del 45%."
        return handler_input.response_builder.speak(speak_output).response

class HelpIntentHandler(AbstractRequestHandler):
    """Handler for Help Intent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "Puedes decir encender la bomba o consultar la humedad. ¿En qué puedo ayudarte?"
        return handler_input.response_builder.speak(speak_output).ask(speak_output).response

class CancelOrStopIntentHandler(AbstractRequestHandler):
    """Handler for Cancel and Stop Intent."""
    def can_handle(self, handler_input):
        return (ask_utils.is_intent_name("AMAZON.CancelIntent")(handler_input) or
                ask_utils.is_intent_name("AMAZON.StopIntent")(handler_input))

    def handle(self, handler_input):
        speak_output = "Adiós!"
        return handler_input.response_builder.speak(speak_output).response

class FallbackIntentHandler(AbstractRequestHandler):
    """Handler for Fallback Intent."""
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        speech = "Hmm, no estoy seguro de eso. Puedes decir encender la bomba o consultar la humedad. ¿Qué te gustaría hacer?"
        reprompt = "No entendí eso. ¿En qué puedo ayudarte?"
        return handler_input.response_builder.speak(speech).ask(reprompt).response

class SessionEndedRequestHandler(AbstractRequestHandler):
    """Handler for Session End."""
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("SessionEndedRequest")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.response

class IntentReflectorHandler(AbstractRequestHandler):
    """The intent reflector is used for interaction model testing and debugging."""
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("IntentRequest")(handler_input)

    def handle(self, handler_input):
        intent_name = ask_utils.get_intent_name(handler_input)
        speak_output = "Activaste el intent " + intent_name + "."
        return handler_input.response_builder.speak(speak_output).response

class CatchAllExceptionHandler(AbstractExceptionHandler):
    """Generic error handling to capture any syntax or routing errors."""
    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        logger.error(exception, exc_info=True)
        speak_output = "Lo siento, tuve problemas para hacer lo que pediste. Por favor intenta de nuevo."
        return handler_input.response_builder.speak(speak_output).ask(speak_output).response

sb = SkillBuilder()

sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(TurnOnIntentHandler())
sb.add_request_handler(TurnOffIntentHandler())
sb.add_request_handler(StateIntentHandler())
sb.add_request_handler(HumedadIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelOrStopIntentHandler())
sb.add_request_handler(FallbackIntentHandler())
sb.add_request_handler(SessionEndedRequestHandler())
sb.add_request_handler(IntentReflectorHandler())

sb.add_exception_handler(CatchAllExceptionHandler())

lambda_handler = sb.lambda_handler()
