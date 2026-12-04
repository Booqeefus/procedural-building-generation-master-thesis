using UnityEngine;
using System.Collections.Generic;
[CreateAssetMenu(fileName = "New Scale Rule", menuName = "Grammar/Rules/Scale Rule")]

public class ScaleRule : GrammarRule
{
    public ScaleDefinition scaleDefinition;

    public override List<Scope> ApplyRule(Scope parentScope)
    {
        List<Scope> newScopes = new List<Scope>();

        Scope scope = parentScope;
        scope.Scale(scaleDefinition.scaleFactors);
        scope.debugColor = scaleDefinition.debugColor;
        newScopes.Add(scope);
        return newScopes;
    }
}