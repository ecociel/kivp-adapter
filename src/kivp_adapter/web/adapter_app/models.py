"""Thin PostgreSQL-native Django models for schemas, mappings, and submissions."""
from __future__ import annotations

import uuid

from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.db.models import CheckConstraint, Index, Q, UniqueConstraint


class CanonicalSchema(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    schema_id = models.CharField(max_length=32)
    schema_id_xdf3 = models.CharField(max_length=32, db_index=True)
    version = models.CharField(max_length=32)
    xdf_version = models.CharField(max_length=16, blank=True, default="")
    name = models.TextField()
    field_count = models.PositiveIntegerField(default=0)
    group_count = models.PositiveIntegerField(default=0)
    rule_count = models.PositiveIntegerField(default=0)
    max_depth = models.PositiveIntegerField(default=0)
    leistungsschluessel = ArrayField(models.CharField(max_length=32), default=list, blank=True)
    baukasten_fields = ArrayField(models.CharField(max_length=64), default=list, blank=True)
    hybrid_json_schema = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["schema_id", "version"]
        constraints = [
            UniqueConstraint(fields=["schema_id", "version"], name="uniq_canonical_schema_id_ver"),
            CheckConstraint(condition=Q(field_count__gte=0), name="chk_canonical_field_count_nonneg"),
        ]
        indexes = [
            Index(fields=["xdf_version", "schema_id"], name="idx_schema_xdf_ver_id"),
        ]

    def __str__(self) -> str:
        return f"{self.schema_id} v{self.version} ({self.name})"


class MappingConfig(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=128)
    version = models.CharField(max_length=32)
    target_schema = models.ForeignKey(
        CanonicalSchema,
        on_delete=models.PROTECT,
        related_name="mappings",
    )
    public_service_urn = models.CharField(max_length=255)
    public_service_name = models.TextField()
    spec_yaml = models.TextField()
    spec_json = models.JSONField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name", "version"]
        constraints = [
            UniqueConstraint(fields=["name", "version"], name="uniq_mapping_name_ver"),
        ]

    def __str__(self) -> str:
        return f"{self.name} v{self.version}"


class SubmissionStatus(models.TextChoices):
    VALIDATED = "validated", "Validated (dry run)"
    VALIDATION_FAILED = "validation_failed", "Validation failed"
    WASM_ESCALATED = "wasm_escalated", "WASM escalation required"
    SUBMITTED_TEST = "submitted_test", "Submitted to FIT-Connect TEST"
    FAILED = "failed", "Submission failed"


class SubmissionRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    mapping = models.ForeignKey(
        MappingConfig,
        on_delete=models.PROTECT,
        related_name="submissions",
    )
    status = models.CharField(
        max_length=24,
        choices=SubmissionStatus.choices,
        default=SubmissionStatus.VALIDATED,
        db_index=True,
    )
    canonical_input = models.JSONField()
    mapped_payload = models.JSONField(default=dict)
    fit_connect_metadata = models.JSONField(default=dict)
    validation_errors = ArrayField(models.TextField(), default=list, blank=True)
    wasm_escalations = models.JSONField(default=list)
    fit_connect_submission_id = models.UUIDField(null=True, blank=True, db_index=True)
    fit_connect_case_id = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.mapping.name} [{self.status}] {self.id}"
