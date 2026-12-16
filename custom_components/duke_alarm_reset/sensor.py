"""Mirror existing Agua IOT sensor states without sending commands."""
from homeassistant.components.sensor import SensorEntity
from homeassistant.core import callback
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import EntityCategory
from .const import DOMAIN, CONF_ALARM_SOURCE, CONF_STATUS_SOURCE
from .model import observed_value


async def async_setup_entry(hass, entry, async_add_entities):
    entities = [DukeObservedSensor(entry, entry.data[CONF_ALARM_SOURCE], "Allarme rilevato", "alarm")]
    if source := entry.data.get(CONF_STATUS_SOURCE):
        entities.append(DukeObservedSensor(entry, source, "Stato rilevato", "status"))
    async_add_entities(entities)


class DukeObservedSensor(SensorEntity):
    _attr_should_poll = False
    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, entry, source, name, suffix):
        self._source = source
        self._attr_name = name
        self._attr_unique_id = f"{entry.entry_id}_{suffix}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Duke – Diagnostica (sola lettura)",
            manufacturer="Duke Alarm Reset",
            model="Diagnostic companion",
        )

    @property
    def available(self):
        return self.native_value is not None

    @property
    def native_value(self):
        state = self.hass.states.get(self._source)
        return observed_value(state.state if state else None)

    @property
    def extra_state_attributes(self):
        return {"source_entity": self._source, "read_only": True}

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self.async_on_remove(async_track_state_change_event(
            self.hass, [self._source], self._source_changed
        ))

    @callback
    def _source_changed(self, event):
        self.async_write_ha_state()
