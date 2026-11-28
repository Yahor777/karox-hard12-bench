You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Update instrumentation for agencies belonging to group(s)

This builds on the research in #3437 and the model definition in #3530.

When the current `TransitAgency` is a member of any `TransitAgencyGroup`, we we want to send a distinct analytics `returned_enrollment` event with `status=success`, for each unique `TransitAgency` instance in all associated `TransitAgencyGroup` instances.

We also want to create a distinct `EnrollmentEvent` instance for each.

## Acceptance Criteria

<!-- Remember to consider edge cases -->

- [x] The core `analytics.Event` class is updated to allow an optional `TransitAgency` param
- [x] Enrollment success metrics are updated to handle when the primary active `TransitAgency` is associated with one or more `TransitAgencyGroup` instance(s), in addition to the case when it has zero such associations
- [x] For all agencies in all groups associated with the primary active agency for the current user
  - [x] A distinct `return_enrollment:success` event is captured in Amplitude for each
  - [x] A distinct `EnrollmentEvent` is captured in the Benefits Administrator for each
- [x] The same logic applies to both self-service and in-person enrollments

## Additional context

`benefits.core.analytics.Event`

https://github.com/cal-itp/benefits/blob/e454ac652a232c298fe8b0d4b0b18198b15a1766/benefits/core/analytics.py#L28

Relevant `enrollment` code

https://github.com/cal-itp/benefits/blob/e454ac652a232c298fe8b0d4b0b18198b15a1766/benefits/enrollment/enrollment.py#L65

Relevant in-person enrollment code

https://github.com/cal-itp/benefits/blob/e454ac652a232c298fe8b0d4b0b18198b15a1766/benefits/in_person/views.py#L83

https://github.com/cal-itp/benefits/blob/e454ac652a232c298fe8b0d4b0b18198b15a1766/benefits/in_person/views.py#L153

### Analytics event

Pseudocode:

```python
# the current agency
current_agency = session.agency(request)

# set of all agencies
group_agencies = current_agency.group_agencies()
group_agencies.add(current_agency)

for group_agency in group_agencies:
    analytics.returned_success(
        # for the group_agency
    )
)
```

### `EnrollmentEvent`

Pseudocode:

```python
# group_agencies is the set from above
for group_agency in group_agencies:
    event = models.EnrollmentEvent.objects.create(
        # for the group_agency
    )
    event.save()
)
```
