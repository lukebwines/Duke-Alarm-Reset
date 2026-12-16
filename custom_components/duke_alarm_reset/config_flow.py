"""Select the existing Agua IOT entities to observe."""
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers import entity_registry as er, selector
from .const import DOMAIN, CONF_ALARM_SOURCE, CONF_STATUS_SOURCE


class DukeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            registry = er.async_get(self.hass)
            alarm = user_input[CONF_ALARM_SOURCE]
            status = user_input.get(CONF_STATUS_SOURCE)
            for key, source in ((CONF_ALARM_SOURCE, alarm), (CONF_STATUS_SOURCE, status)):
                if not source and key == CONF_STATUS_SOURCE:
                    continue
                entity = registry.async_get(source)
                if entity is None or entity.platform != "aguaiot" or entity.domain != "sensor":
                    errors[key] = "invalid_source"
            if status and status == alarm:
                errors[CONF_STATUS_SOURCE] = "duplicate_source"
            if not errors:
                await self.async_set_unique_id(alarm)
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title="Duke – Diagnostica", data=user_input)
        source_selector = selector.EntitySelector(
            selector.EntitySelectorConfig(filter=[selector.EntityFilterSelectorConfig(domain="sensor", integration="aguaiot")])
        )
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_ALARM_SOURCE): source_selector,
                vol.Optional(CONF_STATUS_SOURCE): source_selector,
            }),
            errors=errors,
        )
